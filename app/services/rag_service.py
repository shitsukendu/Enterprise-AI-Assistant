from sqlalchemy.orm import Session

from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.groq_service import generate_ai_response


def generate_rag_response(
    db: Session,
    question: str,
    user_id: int
) -> dict:

    # Retrieve relevant document chunks
    relevant_chunks = retrieve_relevant_chunks(
        db=db,
        question=question,
        user_id=user_id
    )

    if not relevant_chunks:
        return {
            "answer": "No relevant information found. Please upload a PDF document first.",
            "sources": []
        }

    # Prepare context from retrieved chunks
    context = "\n\n".join(relevant_chunks)

    prompt = f"""
You are an Enterprise AI Knowledge Assistant.

Answer the user's question using only the provided document context.

If the answer is not available in the context, clearly say that the uploaded documents do not contain the answer.

Document Context:
{context}

User Question:
{question}

Answer:
"""

    # Generate AI answer using Groq
    answer = generate_ai_response(prompt)

    return {
        "answer": answer,
        "sources": relevant_chunks
    }