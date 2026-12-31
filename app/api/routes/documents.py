from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.document import DocumentResponse
from app.services.document_service import save_document
from app.services.document_processing_service import process_document
from app.core.dependencies import get_current_user
from app.services.document_service import get_user_documents
from app.services.document_service import delete_user_document
from app.services.document_service import get_user_document
from fastapi.responses import FileResponse

import os



router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Documents"]
)


@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=201
)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    document = await save_document(
        db=db,
        file=file,
        user_id=current_user.id
    )

    # Process uploaded PDF for RAG
    try:
        process_document(
            db=db,
            document_id=document.id,
            file_path=document.file_path
        )
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )

    return document


@router.get("/", response_model=list[DocumentResponse])
def list_my_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    documents = get_user_documents(
        db=db,
        user_id=current_user.id
    )
    return documents

@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    document = delete_user_document(
        db=db,
        document_id=document_id,
        user_id=current_user.id
    )

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    return {
        "message": "Document deleted successfully",
        "document_id": document_id
    }

@router.get("/download/{document_id}")
def download_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    document = get_user_document(
        db=db,
        document_id=document_id,
        user_id=current_user.id
    )

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if not os.path.isfile(document.file_path):
        raise HTTPException(
            status_code=404,
            detail="PDF file not found on server"
        )

    return FileResponse(
        path=document.file_path,
        media_type="application/pdf",
        filename=document.filename
    )