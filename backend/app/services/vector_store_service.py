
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
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return len(chunks)
