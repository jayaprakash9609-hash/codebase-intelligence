
import json
import base64
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

API_URL = "https://api.github.com/repos/jayaprakash9609-hash/codebase-intelligence/contents/frontend"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Codebase-Intelligence"
}


def get_github_data(url):
    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=15) as response:
        return json.load(response)


def analyze_repository():

    try:
        # Step 1: Discover files
        files = get_github_data(API_URL)

        print("REPOSITORY ANALYSIS STARTED")
        print("============================")

        for file in files:

            if file["type"] != "file":
                continue

            print("\nFile:", file["name"])
            print("----------------------------")

            # Step 2: Retrieve file content
            file_data = get_github_data(file["url"])

            encoded_content = file_data.get("content", "")

            if file_data.get("encoding") != "base64" or not encoded_content:
                print("Content unavailable through this API response.")
                continue

            # Step 3: Decode content
            decoded_content = base64.b64decode(
                encoded_content
            ).decode("utf-8")

            # Step 4: Display source code
            print(decoded_content)

        print("\nREPOSITORY ANALYSIS COMPLETED")

    except HTTPError as error:
        print("GitHub HTTP error:", error.code)

    except URLError as error:
        print("Connection error:", error.reason)

    except (KeyError, ValueError) as error:
        print("Processing error:", error)


analyze_repository()
