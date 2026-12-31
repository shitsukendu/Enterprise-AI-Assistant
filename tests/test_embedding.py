from app.services.embedding_service import generate_embeddings


def test_embedding_generation():

    text_chunks = [
        "Enterprise AI Knowledge Assistant",
        "FastAPI is used for backend development",
        "PostgreSQL is a relational database"
    ]

    embeddings = generate_embeddings(text_chunks)

    assert len(embeddings) == 3
    assert len(embeddings[0]) == 384
    assert all(len(vector) == 384 for vector in embeddings)

    print("Embedding Generation Successful!")
    print("Total Embeddings:", len(embeddings))
    print("Vector Dimensions:", len(embeddings[0]))