from groq import Groq

from app.core.config import GROQ_API_KEY


client = Groq(api_key=GROQ_API_KEY)


def generate_ai_response(question: str) -> str:

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful Enterprise AI Knowledge Assistant."
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.3,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content