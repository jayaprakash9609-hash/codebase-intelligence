
import json
import base64
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# GitHub API URL
API_URL = "https://api.github.com/repos/jayaprakash9609-hash/codebase-intelligence/contents/frontend/index.html"

# Create a request
request = Request(
    API_URL,
    headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "Codebase-Intelligence"
    }
)

try:
    # Send request and receive JSON
    with urlopen(request, timeout=15) as response:
        data = json.load(response)

    # Extract Base64 content
    encoded_content = data["content"]

    # Decode Base64 into original HTML
    decoded_content = base64.b64decode(
        encoded_content
    ).decode("utf-8")

    # Display the result
    print("File:", data["path"])
    print("\nOriginal source code:\n")
    print(decoded_content)

except HTTPError as error:
    print("GitHub HTTP error:", error.code)

except URLError as error:
    print("Connection error:", error.reason)

except (KeyError, ValueError) as error:
    print("Response processing error:", error)
