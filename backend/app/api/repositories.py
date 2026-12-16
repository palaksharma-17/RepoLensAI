
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.github_url import parse_github_url
from app.services.github_service import (
    get_repository,
    get_repository_tree
)
from app.services.file_filter import filter_repository_files
from app.services.file_content_service import get_file_content
from app.services.code_analysis_service import analyze_python_file
from app.services.groq_service import explain_code
from app.services.indexing_service import index_repository_files
from app.services.rag_service import answer_repository_question


router = APIRouter(
    prefix="/api/repositories",
    tags=["Repositories"]
)


# Request model for repository analysis
class RepositoryRequest(BaseModel):
    repo_url: str


# Request model for repository questions
class RepositoryQuestionRequest(BaseModel):
    repo_url: str
    question: str


# --------------------------------------------------
# 1. ANALYZE REPOSITORY
# --------------------------------------------------

@router.post("/analyze")
def analyze_repository(request: RepositoryRequest):
    try:
        owner, repo = parse_github_url(request.repo_url)

        repository = get_repository(owner, repo)

        tree = get_repository_tree(
            owner,
            repo,
            repository["default_branch"]
        )

        filtered_files = filter_repository_files(tree["tree"])

        for file in filtered_files:
            file_path = file["path"]

            file["content"] = get_file_content(
                owner,
                repo,
                file_path
            )

        return {
            "repository": {
                "name": repository["name"],
                "owner": repository["owner"]["login"],
                "description": repository["description"],
                "language": repository["language"],
                "default_branch": repository["default_branch"],
                "stars": repository["stargazers_count"],
                "forks": repository["forks_count"],
            },
            "files": filtered_files
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve repository: {str(error)}"
        )


# --------------------------------------------------
# 2. ANALYZE CODE AND INDEX REPOSITORY
# --------------------------------------------------

@router.post("/analyze-code")
def analyze_repository_code(request: RepositoryRequest):
    try:
        owner, repo = parse_github_url(request.repo_url)

        repository = get_repository(owner, repo)

        tree = get_repository_tree(
            owner,
            repo,
            repository["default_branch"]
        )

        filtered_files = filter_repository_files(tree["tree"])

        # Limit Groq explanations to avoid excessive API usage.
        ai_explanation_count = 0
        max_ai_explanations = 3
        max_file_characters = 6000

        for file in filtered_files:
            file_path = file["path"]

            file["content"] = get_file_content(
                owner,
                repo,
                file_path
            )

            if file_path.endswith(".py"):

                # Analyze Python code using AST.
                file["analysis"] = analyze_python_file(
                    file_path,
                    file["content"]
                )

                # Generate AI explanations for limited files.
                if (
                    ai_explanation_count < max_ai_explanations
                    and len(file["content"]) < max_file_characters
                ):
                    file["ai_explanation"] = explain_code(
                        file["content"]
                    )

                    ai_explanation_count += 1

        # Index repository files with repository identity.
        repo_id = f"{owner}/{repo}"

        indexing_result = index_repository_files(
            filtered_files,
            repo_id
        )

        # Generate repository-level summary.
        python_analyses = [
            file["analysis"]
            for file in filtered_files
            if "analysis" in file
            and file["analysis"]["status"] == "success"
        ]

        summary = {
            "total_files": len(filtered_files),
            "python_files_analyzed": len(python_analyses),
            "total_functions": sum(
                len(item["functions"])
                for item in python_analyses
            ),
            "total_classes": sum(
                len(item["classes"])
                for item in python_analyses
            ),
            "total_imports": sum(
                len(item["imports"])
                for item in python_analyses
            )
        }

        return {
            "summary": summary,
            "indexing": indexing_result,
            "repository": {
                "name": repository["name"],
                "owner": repository["owner"]["login"],
                "description": repository["description"],
                "language": repository["language"],
                "default_branch": repository["default_branch"],
                "stars": repository["stargazers_count"],
                "forks": repository["forks_count"],
            },
            "files": filtered_files
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to analyze repository: {str(error)}"
        )


# --------------------------------------------------
# 3. ASK QUESTIONS ABOUT A REPOSITORY (RAG)
# --------------------------------------------------

@router.post("/ask")
def ask_repository_question(request: RepositoryQuestionRequest):
    try:
        # Extract repository owner and name.
        owner, repo = parse_github_url(request.repo_url)

        # Create repository identity.
        repo_id = f"{owner}/{repo}"

        # Generate answer using RAG.
        answer = answer_repository_question(
            request.question,
            repo_id
        )

        return {
            "repository": repo_id,
            "question": request.question,
            "answer": answer
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to answer question: {str(error)}"
        )
