from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
from app.services.embedding_service import generate_embeddings


def process_document(
    db: Session,
    document_id: int,
    file_path: str
) -> int:

    # Step 1: Extract text from PDF
    extracted_text = extract_text_from_pdf(file_path)

    if not extracted_text:
        raise ValueError("No text could be extracted from the PDF.")

    # Step 2: Split text into chunks
    chunks = chunk_text(
        extracted_text,
        chunk_size=500,
        chunk_overlap=50
    )

    if not chunks:
        raise ValueError("No text chunks were generated.")

    # Step 3: Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Step 4: Store chunks and embeddings
    chunk_records = []

    for index, (content, embedding) in enumerate(
        zip(chunks, embeddings)
    ):
        chunk_records.append(
            DocumentChunk(
                document_id=document_id,
                chunk_index=index,
                chunk_text=content,
                embedding=embedding
            )
        )

    db.add_all(chunk_records)
    db.commit()

    return len(chunk_records)