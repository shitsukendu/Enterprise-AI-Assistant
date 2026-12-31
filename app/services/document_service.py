import os
import uuid

from fastapi import UploadFile, HTTPException, status
from sqlalchemy.orm import Session

from app.models.document import Document


UPLOAD_DIR = "uploads"


async def save_document(
    db: Session,
    file: UploadFile,
    user_id: int
):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    original_filename = file.filename or "document.pdf"

    file_extension = os.path.splitext(original_filename)[1].lower()

    if file_extension != ".pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed"
        )

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file content type"
        )

    unique_filename = f"{uuid.uuid4().hex}.pdf"

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    file_size = 0

    try:
        with open(file_path, "wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                file_size += len(chunk)

                if file_size > 10 * 1024 * 1024:
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail="File size must not exceed 10 MB"
                    )

                buffer.write(chunk)

        if file_size == 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Empty files are not allowed"
            )

        document = Document(
            filename=original_filename,
            file_path=file_path,
            content_type=file.content_type,
            file_size=file_size,
            uploaded_by_id=user_id
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    except Exception:
        db.rollback()

        if os.path.exists(file_path):
            os.remove(file_path)

        raise

    finally:
        await file.close()


def get_user_documents(db: Session, user_id: int):
    return (
        db.query(Document)
        .filter(Document.uploaded_by_id == user_id)
        .order_by(Document.created_at.desc())
        .all()
    )


def delete_user_document(db: Session, document_id: int, user_id: int):
    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.uploaded_by_id == user_id
        )
        .first()
    )

    if not document:
        return None

    if os.path.exists(document.file_path):
        os.remove(document.file_path)

    db.delete(document)
    db.commit()

    return document

def get_user_document(
    db: Session,
    document_id: int,
    user_id: int
):
    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.uploaded_by_id == user_id
        )
        .first()
    )

    if not document:
        return None

    return document
