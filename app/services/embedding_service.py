from fastembed import TextEmbedding

# Load local embedding model
embedding_model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


def generate_embeddings(text_chunks: list[str]) -> list[list[float]]:
    if not text_chunks:
        return []

    embeddings = list(embedding_model.embed(text_chunks))

    return [embedding.tolist() for embedding in embeddings]