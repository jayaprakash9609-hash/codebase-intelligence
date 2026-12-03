
import ast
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


class CodeVisitor(ast.NodeVisitor):

    def __init__(self):
        self.imports = []
        self.classes = []
        self.functions = []
        self.methods = []
        self.class_stack = []

    def visit_Import(self, node):
        for item in node.names:
            self.imports.append(item.name)

    def visit_ImportFrom(self, node):
        self.imports.append(node.module or "")

    def visit_ClassDef(self, node):
        self.classes.append(node.name)

        self.class_stack.append(node.name)
        self.generic_visit(node)
        self.class_stack.pop()

    def visit_FunctionDef(self, node):

        if self.class_stack:
            self.methods.append(node.name)
        else:
            self.functions.append(node.name)

        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node):

        if self.class_stack:
            self.methods.append(node.name)
        else:
            self.functions.append(node.name)

        self.generic_visit(node)


def fetch_data(url):

    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=20) as response:
        return json.load(response)


def analyze_python_file(file_url, file_path):

    data = fetch_data(file_url)

    if data.get("encoding") != "base64":
        print("Unsupported encoding:", file_path)
        return False

    encoded = data.get("content", "")

    if not encoded:
        print("No content available:", file_path)
        return False

    source = base64.b64decode(encoded).decode(
        "utf-8",
        errors="replace"
    )

    try:
        tree = ast.parse(source, filename=file_path)
    except SyntaxError as error:
        print("Syntax error in:", file_path, error)
        return False

    visitor = CodeVisitor()
    visitor.visit(tree)

    print("\n================================")
    print("FILE:", file_path)
    print("================================")

    print("Imports:", visitor.imports)
    print("Classes:", visitor.classes)
    print("Functions:", visitor.functions)
    print("Methods:", visitor.methods)

    return True


def scan_directory(url):

    items = fetch_data(url)
    analyzed_count = 0

    for item in items:

        if item["type"] == "dir":

            analyzed_count += scan_directory(item["url"])

        elif item["type"] == "file":

            if item["name"].endswith(".py"):

                success = analyze_python_file(
                    item["url"],
                    item["path"]
                )

                if success:
                    analyzed_count += 1

    return analyzed_count


try:

    print("CODE STRUCTURE ANALYZER")
    print("=======================")

    total = scan_directory(API_URL)

    print("\n=======================")
    print("ANALYSIS COMPLETED")
    print("Python files analyzed:", total)

except HTTPError as error:

    print("GitHub HTTP error:", error.code)

except URLError as error:

    print("Connection error:", error.reason)

except (KeyError, ValueError) as error:

    print("Processing error:", error)

