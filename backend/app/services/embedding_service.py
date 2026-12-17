
from sentence_transformers import SentenceTransformer

# Load a lightweight embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks: list[str]):
    """
    Convert code chunks into numerical embeddings.
    """

    embeddings = model.encode(chunks)

    return embeddings
