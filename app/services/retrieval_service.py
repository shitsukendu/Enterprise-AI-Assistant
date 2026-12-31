import math

from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.models.document import Document
from app.services.embedding_service import generate_embeddings


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float]
) -> float:
    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_relevant_chunks(
    db: Session,
    question: str,
    user_id: int,
    top_k: int = 3
) -> list[str]:

    question_embedding = generate_embeddings([question])[0]

    chunks = (
        db.query(DocumentChunk)
        .join(
            Document,
            DocumentChunk.document_id == Document.id
        )
        .filter(Document.uploaded_by_id == user_id)
        .all()
    )

    scored_chunks = []

    for chunk in chunks:
        score = cosine_similarity(
            question_embedding,
            chunk.embedding
        )

        scored_chunks.append((score, chunk.chunk_text))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        chunk_text
        for score, chunk_text in scored_chunks[:top_k]
    ]