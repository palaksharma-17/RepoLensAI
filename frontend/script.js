
// Backend API address
const API_BASE_URL = "";

// Get HTML elements
const repoUrlInput = document.getElementById("repoUrl");
const analyzeBtn = document.getElementById("analyzeBtn");
const analysisStatus = document.getElementById("analysisStatus");

const repositoryResults = document.getElementById("repositoryResults");
const repositoryInfo = document.getElementById("repositoryInfo");
const analysisSummary = document.getElementById("analysisSummary");

const questionInput = document.getElementById("question");
const askBtn = document.getElementById("askBtn");
const questionStatus = document.getElementById("questionStatus");

const answerSection = document.getElementById("answerSection");
const answerElement = document.getElementById("answer");


// ------------------------------------------
// 1. ANALYZE GITHUB REPOSITORY
// ------------------------------------------

analyzeBtn.addEventListener("click", async () => {

    const repoUrl = repoUrlInput.value.trim();

    if (!repoUrl) {
        analysisStatus.textContent = "Please enter a GitHub repository URL.";
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";
    analysisStatus.textContent = "Fetching and analyzing repository. Please wait.";

    repositoryResults.classList.add("hidden");
    answerSection.classList.add("hidden");

    try {

        const response = await fetch(
            `${API_BASE_URL}/api/repositories/analyze-code`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    repo_url: repoUrl
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Repository analysis failed.");
        }

        // Display repository information
        const repo = data.repository;

        repositoryInfo.textContent =
            `Name: ${repo.name}
Owner: ${repo.owner}
Description: ${repo.description || "No description available"}
Language: ${repo.language || "Not specified"}
Stars: ${repo.stars}
Forks: ${repo.forks}`;

        // Display analysis summary
        const summary = data.summary;
        const indexing = data.indexing;

        analysisSummary.textContent =
            `Total Files: ${summary.total_files}
Python Files Analyzed: ${summary.python_files_analyzed}
Functions Found: ${summary.total_functions}
Classes Found: ${summary.total_classes}
Imports Found: ${summary.total_imports}
Files Indexed: ${indexing.files_indexed}
Code Chunks Stored: ${indexing.chunks_stored}`;

        repositoryResults.classList.remove("hidden");

        analysisStatus.textContent =
            "Repository analyzed and indexed successfully!";

    } catch (error) {

        analysisStatus.textContent =
            "Error: " + error.message;

    } finally {

        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyze Repository";

    }

});


// ------------------------------------------
// 2. ASK QUESTIONS ABOUT REPOSITORY
// ------------------------------------------

askBtn.addEventListener("click", async () => {

    const repoUrl = repoUrlInput.value.trim();
    const question = questionInput.value.trim();

    if (!repoUrl) {
        questionStatus.textContent =
            "Please enter a GitHub repository URL first.";
        return;
    }

    if (!question) {
        questionStatus.textContent =
            "Please enter your question.";
        return;
    }

    askBtn.disabled = true;
    askBtn.textContent = "Thinking...";
    questionStatus.textContent =
        "Searching repository code and generating an answer...";

    answerSection.classList.add("hidden");

    try {

        const response = await fetch(
            `${API_BASE_URL}/api/repositories/ask`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    repo_url: repoUrl,
                    question: question
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Failed to generate answer.");
        }

        // Display AI-generated answer
        answerElement.textContent = data.answer;

        answerSection.classList.remove("hidden");

        questionStatus.textContent =
            "Answer generated successfully!";

    } catch (error) {

        questionStatus.textContent =
            "Error: " + error.message;

    } finally {

        askBtn.disabled = false;
        askBtn.textContent = "Ask AI";

    }

});
