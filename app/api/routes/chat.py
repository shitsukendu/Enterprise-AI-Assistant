from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.core.dependencies import get_current_user
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag_service import generate_rag_response
from app.services.chat_history_service import save_chat_history


router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)


@router.post("/", response_model=ChatResponse)
def chat_with_documents(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = generate_rag_response(
        db=db,
        question=request.question,
        user_id=current_user.id
    )

    save_chat_history(
        db=db,
        user_id=current_user.id,
        question=request.question,
        answer=result["answer"]
    )

    return ChatResponse(
        question=request.question,
        answer=result["answer"],
        sources=result["sources"]
    )