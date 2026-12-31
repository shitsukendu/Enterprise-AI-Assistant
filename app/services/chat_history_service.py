from sqlalchemy.orm import Session

from app.models.chat_history import ChatHistory


def save_chat_history(
    db: Session,
    user_id: int,
    question: str,
    answer: str
) -> ChatHistory:

    chat = ChatHistory(
        user_id=user_id,
        question=question,
        answer=answer
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return chat


def get_user_chat_history(
    db: Session,
    user_id: int
) -> list[ChatHistory]:

    return (
        db.query(ChatHistory)
        .filter(ChatHistory.user_id == user_id)
        .order_by(ChatHistory.created_at.desc())
        .all()
    )


def delete_user_chat_history(
    db: Session,
    user_id: int
) -> int:

    deleted_count = (
        db.query(ChatHistory)
        .filter(ChatHistory.user_id == user_id)
        .delete(synchronize_session=False)
    )

    db.commit()

    return deleted_count