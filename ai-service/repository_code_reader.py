
import os
import json
import base64

from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


OWNER = "jayaprakash9609-hash"
REPO = "codebase-intelligence"

API_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/contents"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Codebase-Intelligence"
}

# Read only common text-based source files
TEXT_EXTENSIONS = {
    ".py", ".html", ".css", ".js",
    ".java", ".json", ".md", ".txt",
    ".xml", ".sql", ".ts", ".tsx",
    ".jsx", ".yml", ".yaml"
}


def fetch_data(url):

    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=20) as response:
        return json.load(response)


def scan_and_read(url, level=0):

    total = 0
    items = fetch_data(url)

    for item in items:

        name = item["name"]
        path = item["path"]
        item_type = item["type"]

        if item_type == "dir":

            print("\n" + "    " * level + "[DIR]", name)

            total += scan_and_read(item["url"], level + 1)

        elif item_type == "file":

            extension = os.path.splitext(name)[1].lower()

            if extension not in TEXT_EXTENSIONS:
                continue

            print("\n" + "=" * 55)
            print("FILE:", path)
            print("=" * 55)

            file_data = fetch_data(item["url"])

            if file_data.get("encoding") != "base64":
                print("Unsupported content encoding.")
                continue

            encoded = file_data.get("content", "")

            if not encoded:
                print("No content returned.")
                continue

            decoded = base64.b64decode(
                encoded
            ).decode("utf-8", errors="replace")

            print(decoded)

            total += 1

    return total


try:

    print("FULL REPOSITORY CODE READER")
    print("===========================")

    total_files = scan_and_read(API_URL)

    print("\n===========================")
    print("READING COMPLETED")
    print("Total source files read:", total_files)

except HTTPError as error:
    print("GitHub HTTP error:", error.code)

except URLError as error:
    print("Connection error:", error.reason)

except (KeyError, ValueError) as error:
    print("Processing error:", error)

except TimeoutError:
    print("Request timed out.")
