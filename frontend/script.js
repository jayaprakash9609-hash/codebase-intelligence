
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
