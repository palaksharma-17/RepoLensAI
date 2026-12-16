from app.services.chunking_service import chunk_code
from app.services.embedding_service import generate_embeddings
from app.services.vector_store_service import store_embeddings


def index_repository_files(files, repo_id):
    """
    Process Python files and store their code chunks
    and embeddings for a specific repository.
    """

    total_files_indexed = 0
    total_chunks_stored = 0

    for file in files:

        file_path = file["path"]
        source_code = file.get("content", "")

        # Process only Python files
        if not file_path.endswith(".py"):
            continue

        if not source_code.strip():
            continue

        # Step 1: Divide source code into chunks
        chunks = chunk_code(source_code)

        if not chunks:
            continue

        # Step 2: Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Step 3: Store chunks with repository identity
        stored_count = store_embeddings(
            chunks,
            embeddings,
            file_path,
            repo_id
        )

        total_files_indexed += 1
        total_chunks_stored += stored_count

    return {
        "files_indexed": total_files_indexed,
        "chunks_stored": total_chunks_stored
    }