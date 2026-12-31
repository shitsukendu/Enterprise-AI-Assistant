from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.core.dependencies import get_current_user
from app.schemas.chat_history import ChatHistoryResponse
from app.services.chat_history_service import (
    get_user_chat_history,
    delete_user_chat_history
)


router = APIRouter(
    prefix="/api/v1/chat-history",
    tags=["Chat History"]
)


@router.get("/", response_model=list[ChatHistoryResponse])
def list_chat_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_chat_history(
        db=db,
        user_id=current_user.id
    )


@router.delete("/")
def clear_chat_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted_count = delete_user_chat_history(
        db=db,
        user_id=current_user.id
    )

    return {
        "message": "Chat history deleted successfully",
        "deleted_count": deleted_count
    }