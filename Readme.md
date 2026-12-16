# RepoMind – GitHub Repository Code Explainer

**Understand any GitHub repository, explore its code structure, and get AI-powered answers to your questions.**

RepoMind is an AI-powered GitHub Repository Code Explainer that helps developers understand unfamiliar codebases without manually going through every file.

It analyzes a GitHub repository, extracts useful information from its source code, and uses Retrieval-Augmented Generation (RAG) to answer questions based on the repository's actual code.

## 🚀 Key Features

- **GitHub Repository Analysis:** Analyze repositories directly using their GitHub URL.
- **Code Structure Extraction:** Identify Python functions, classes, parameters, and imports using Python AST.
- **Intelligent Code Chunking:** Divide source code into smaller chunks for efficient processing and retrieval.
- **Semantic Search:** Find relevant code using Sentence Transformers embeddings.
- **Vector Database:** Store and retrieve code embeddings using ChromaDB.
- **AI-Powered Code Explanation:** Ask questions about the repository and receive contextual answers using Groq's LLM API.
- **Interactive Web Interface:** Use a simple frontend to analyze repositories and ask questions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core backend development |
| FastAPI | Backend API development |
| GitHub REST API | Fetch repository information and source files |
| Python AST | Extract code structure |
| Sentence Transformers | Generate text embeddings |
| ChromaDB | Store and retrieve vector embeddings |
| RAG | Retrieve relevant code before generating answers |
| Groq API | AI-powered responses |
| HTML, CSS, JavaScript | Frontend development |

## 🧠 How RepoMind Works

1. **Repository Input:** The user provides a public GitHub repository URL.
2. **Repository Fetching:** RepoMind uses the GitHub API to retrieve repository details and source files.
3. **Code Analysis:** Python AST extracts information such as functions, classes, and imports.
4. **Code Chunking:** The source code is divided into smaller chunks.
5. **Embedding Generation:** Sentence Transformers converts the chunks into numerical vector representations.
6. **Vector Storage:** ChromaDB stores the embeddings for semantic retrieval.
7. **Question Answering:** When a user asks a question, RepoMind retrieves relevant code chunks and sends the context to the Groq LLM.
8. **AI Response:** The system generates an explanation based on the retrieved repository context.

## 🏗️ Project Structure

```text
RepoMind/
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── api/
│       └── services/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RepoMind
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual GitHub repository URL.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own API keys:

```env
GITHUB_TOKEN=your_github_token
GROQ_API_KEY=your_groq_api_key
```

**Note:** Never upload your `.env` file or expose your API keys on GitHub.

### 5. Run the Application

Start the FastAPI application using:

```bash
uvicorn backend.app.main:app --reload
```

If your project uses a different Python module path, adjust the command accordingly.

Open the application in your browser at:

```text
http://127.0.0.1:8000
```

FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## 🎯 Project Objectives

- Simplify the process of understanding large GitHub repositories.
- Reduce the time developers spend navigating unfamiliar code.
- Make code exploration easier through natural-language questions.
- Demonstrate the practical application of Generative AI, RAG, embeddings, and vector databases.

## 🔮 Future Enhancements

- Support for additional programming languages.
- Improved code-level explanations and dependency analysis.
- Repository architecture visualization.
- More advanced code search and retrieval techniques.
- Cloud deployment and improved scalability.

## 👥 Contributors

This project is developed collaboratively. Contributions from team members are welcome.

## 📌 Note

RepoMind is an educational and development project designed to demonstrate AI-powered code understanding using Retrieval-Augmented Generation.

---

**RepoMind – Making Codebases Easier to Understand.**