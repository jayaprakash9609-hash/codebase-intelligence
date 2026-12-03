
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# GitHub API endpoint
API_URL = "https://api.github.com/repos/jayaprakash9609-hash/codebase-intelligence/contents/frontend"

# Create request
request = Request(
    API_URL,
    headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "Codebase-Intelligence"
    }
)

try:
    # Get repository files
    with urlopen(request, timeout=15) as response:
        files = json.load(response)

    print("Files inside frontend:\n")

    # Display file information
    for item in files:
        print("Name:", item["name"])
        print("Path:", item["path"])
        print("Type:", item["type"])
        print("----------------------")

except HTTPError as error:
    print("GitHub HTTP error:", error.code)

except URLError as error:
    print("Connection error:", error.reason)
