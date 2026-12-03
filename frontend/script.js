
// Get the HTML elements
const repositoryInput = document.getElementById("repositoryUrl");
const analyzeButton = document.getElementById("analyzeButton");
const results = document.getElementById("results");

// Listen for button clicks
analyzeButton.addEventListener("click", function () {

    // Get the entered repository URL
    const repositoryUrl = repositoryInput.value.trim();

    // Check whether the input is empty
    if (repositoryUrl === "") {
        alert("Please enter a GitHub repository URL.");
        return;
    }

    // Check whether it is a GitHub URL
    if (!repositoryUrl.startsWith("https://github.com/")) {
        alert("Please enter a valid GitHub URL.");
        return;
    }

    // Display a confirmation message
    results.innerHTML = `
        <h2>Repository Submitted!</h2>
        <p>Repository URL:</p>
        <p>${repositoryUrl}</p>
        <p>Our analyzer will process this repository in a future step.</p>
    `;

});

// Load dependency graph from JSON
const dependencyGraphContainer =
    document.getElementById("dependencyGraph");

async function renderDependencyGraph() {

    try {

        // Fetch dependency JSON
        const response = await fetch(
            "../ai-service/dependency_graph.json"
        );

        if (!response.ok) {
            throw new Error("Could not load dependency graph");
        }

        const dependencies = await response.json();

        dependencyGraphContainer.replaceChildren();

        // Find all dependency relationships
        const edges = Object.entries(dependencies)
            .flatMap(([file, targets]) =>
                targets.map(target => ({ file, target }))
            );

        if (edges.length === 0) {
            dependencyGraphContainer.textContent =
                "No internal dependencies found.";
            return;
        }

        // Display each relationship
        edges.forEach(edge => {

            const source = document.createElement("div");
            source.className = "dependency-node";

            const sourceTitle = document.createElement("h3");
            sourceTitle.textContent = edge.file;

            source.appendChild(sourceTitle);

            const arrow = document.createElement("div");
            arrow.className = "dependency-arrow";
            arrow.textContent = "↓";

            const target = document.createElement("div");
            target.className = "dependency-node";

            const targetTitle = document.createElement("h3");
            targetTitle.textContent = edge.target;

            target.appendChild(targetTitle);

            dependencyGraphContainer.append(
                source,
                arrow,
                target
            );

        });

    } catch (error) {

        console.error("Graph loading error:", error);

        dependencyGraphContainer.textContent =
            "Error loading dependency graph: " + error.message;
    }
}

// Start visualization
renderDependencyGraph();

fetch("../ai-service/dependency_graph.json")