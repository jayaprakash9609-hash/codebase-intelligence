from pathlib import Path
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

def fetch_data(url):

    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=20) as response:
        return json.load(response)

# Recursively retrieve Python files
def collect_python_files(url):

    python_files = {}
    items = fetch_data(url)

    if not isinstance(items, list):
        raise ValueError("Expected a directory listing")

    for item in items:

        if item["type"] == "dir":

            python_files.update(
                collect_python_files(item["url"])
            )

        elif item["type"] == "file" and item["name"].endswith(".py"):

            data = fetch_data(item["url"])

            if data.get("encoding") != "base64":
                continue

            encoded = data.get("content", "")

            if not encoded:
                continue

            source = base64.b64decode(
                encoded
            ).decode("utf-8", errors="replace")

            python_files[item["path"]] = source

    return python_files

# Extract imported modules using AST
def extract_imports(source):

    tree = ast.parse(source)

    imports = set()

    for node in ast.walk(tree):

        if isinstance(node, ast.Import):

            for alias in node.names:
                imports.add(alias.name.split(".")[0])

        elif isinstance(node, ast.ImportFrom):

            if node.module:
                imports.add(node.module.split(".")[0])

    return imports

def analyze_dependencies():

    print("DEPENDENCY ANALYZER")
    print("===================")

    # Step 1: Retrieve Python files
    files = collect_python_files(API_URL)

    # Step 2: Map module names to file paths
    module_index = {}

    for path in files:

        module_name = path.split("/")[-1][:-3]
        module_index[module_name] = path

    dependencies = {}
    total_imports = 0

    # Step 3: Analyze imports
    for path, source in files.items():

        print("\nFILE:", path)

        try:
            imports = extract_imports(source)

        except SyntaxError as error:
            print("Syntax error:", error)
            continue

        total_imports += len(imports)

        print("Imports:", sorted(imports))

        local_dependencies = []

        for module in sorted(imports):

            if module in module_index:

                target = module_index[module]

                if target != path:
                    local_dependencies.append(target)

        dependencies[path] = local_dependencies

        print("Internal dependencies:")

        if local_dependencies:

            for dependency in local_dependencies:
                print("  ->", dependency)

        else:
            print("  None")

    
    # Save dependency information as JSON
    output_path = Path(__file__).with_name("dependency_graph.json")

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(dependencies, file, indent=4)

    print("\nDependency graph saved to:", output_path)

    # Step 4: Display summary
    total_edges = sum(
        len(items) for items in dependencies.values()
    )

    print("\n===================")
    print("ANALYSIS COMPLETED")
    print("Python files analyzed:", len(files))
    print("Imports discovered:", total_imports)
    print("Internal dependency links:", total_edges)

try:

    analyze_dependencies()

except HTTPError as error:
    print("GitHub HTTP error:", error.code)

except URLError as error:
    print("Connection error:", error.reason)

except (KeyError, ValueError) as error:
    print("Processing error:", error)