
def chunk_code(source_code: str, chunk_size: int = 1000, overlap: int = 200):
    """
    Divide source code into smaller overlapping chunks.
    """

    chunks = []

    start = 0

    while start < len(source_code):
        end = start + chunk_size

        chunk = source_code[start:end]

        if chunk.strip():
            chunks.append(chunk)

        start += max(1, chunk_size - overlap)

    return chunks
