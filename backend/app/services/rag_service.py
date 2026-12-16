from app.services.retrieval_service import retrieve_relevant_code
from app.services.groq_service import client

def answer_repository_question(question: str, repo_id: str):
    """
    Answer a user's question using code from a specific repository.
    """

    # Validate inputs
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    if not repo_id or not repo_id.strip():
        raise ValueError("Repository ID cannot be empty")

    # Step 1: Retrieve relevant code
    results = retrieve_relevant_code(
        question,
        repo_id,
        top_k=3
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0] or []

    if not documents:
        return "No relevant code found in this repository."

    # Step 2: Prepare retrieved code as context
    context_parts = []

    for document, metadata in zip(documents, metadatas):
        file_path = metadata.get("file_path", "Unknown file")

        context_parts.append(
            f"File: {file_path}\n\n"
            f"Code:\n{document}\n"
            "-------------------------"
        )

    context = "\n\n".join(context_parts)

    # Step 3: Create the RAG prompt
    prompt = f"""
You are an expert programming assistant.

Answer the user's question using only the repository code provided below.

Instructions:
1. Explain in simple language.
2. Use the retrieved code as your context.
3. Do not invent functions or behavior.
4. If the retrieved code does not contain enough information,
   clearly say so.

Repository Code:
{context}

User Question:
{question}
"""

    # Step 4: Generate answer using Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content



