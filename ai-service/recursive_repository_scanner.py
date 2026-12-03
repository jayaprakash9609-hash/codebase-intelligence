
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# Repository information
OWNER = "jayaprakash9609-hash"
REPO = "codebase-intelligence"

ROOT_URL = (
    f"https://api.github.com/repos/{OWNER}/{REPO}/contents"
)

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Codebase-Intelligence",
    "X-GitHub-Api-Version": "2026-03-10"
}

# Store discovered file paths
all_files = []


def fetch_data(url):

    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=20) as response:
        return json.load(response)


def scan_directory(url, level=0):

    items = fetch_data(url)

    if not isinstance(items, list):
        raise ValueError("Expected a directory listing from GitHub.")

    for item in items:

        name = item.get("name", "unknown")
        item_type = item.get("type", "unknown")

        indentation = "    " * level

        if item_type == "dir":

            print(indentation + "[DIR] " + name + "/")

            # Recursively scan the subdirectory
            scan_directory(item["url"], level + 1)

        elif item_type == "file":

            print(indentation + "[FILE] " + name)

            all_files.append(item["path"])

        else:

            print(indentation + "[" + item_type.upper() + "] " + name)


try:

    print("RECURSIVE REPOSITORY SCANNER")
    print("============================\n")

    scan_directory(ROOT_URL)

    print("\n============================")
    print("SCAN COMPLETED")

    print("Total files discovered:", len(all_files))

    print("\nAll discovered file paths:")

    for path in all_files:
        print("-", path)

except HTTPError as error:

    print("GitHub HTTP error:", error.code)

except URLError as error:

    print("Connection error:", error.reason)

except (KeyError, ValueError) as error:

    print("Processing error:", error)
