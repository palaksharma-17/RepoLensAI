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

    # Step 1: Convert the user's question into an embedding
    question_embedding = generate_embeddings([question])

    # Step 2: Search only within the requested repository
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=top_k,
        where={"repo_id": repo_id}
    )

    return results