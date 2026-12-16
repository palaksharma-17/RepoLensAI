from app.services.embedding_service import generate_embeddings
from app.services.vector_store_service import collection

def retrieve_relevant_code(
    question: str,
    repo_id: str,
    top_k: int = 3
):
    """
    Retrieve relevant code chunks from a specific repository.
    """

    # Validate user input
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    if not repo_id or not repo_id.strip():
        raise ValueError("Repository ID cannot be empty")

    if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
        raise ValueError("top_k must be a positive integer")

    # Step 1: Convert question into an embedding
    question_embedding = generate_embeddings([question])

    # Step 2: Search within the requested repository
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=top_k,
        where={"repo_id": repo_id}
    )

    return results



