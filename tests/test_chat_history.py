from app.services.chat_history_service import (
    save_chat_history,
    get_user_chat_history,
    delete_user_chat_history
)


def test_chat_history_operations(db_session):
    user_id = 1

    # Save chat history
    chat = save_chat_history(
        db=db_session,
        user_id=user_id,
        question="What is FastAPI?",
        answer="FastAPI is a Python web framework."
    )

    assert chat.id is not None
    assert chat.question == "What is FastAPI?"

    # Retrieve chat history
    history = get_user_chat_history(
        db=db_session,
        user_id=user_id
    )

    assert len(history) >= 1

    # Delete chat history
    deleted_count = delete_user_chat_history(
        db=db_session,
        user_id=user_id
    )

    assert deleted_count >= 1

    print("Chat History Test Successful!")