
import chromadb

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path="D:/Rag/chroma_db"
)

# Create or load the collection
collection = client.get_or_create_collection(
    name="github_code"
)


def store_embeddings(chunks, embeddings, file_path, repo_id):
    """
    Store code chunks and embeddings with repository metadata.
    """

    if not chunks:
        return 0

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks must match number of embeddings"
        )

    if not file_path or not repo_id:
        raise ValueError("file_path and repo_id are required")

    if any(not chunk or not chunk.strip() for chunk in chunks):
        raise ValueError("Chunks cannot be empty")

    embedding_list = embeddings.tolist()

    ids = [
        f"{repo_id}:{file_path}:{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "file_path": file_path,
            "repo_id": repo_id
        }
        for _ in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embedding_list,
        metadatas=metadatas
    )

    return len(chunks)
