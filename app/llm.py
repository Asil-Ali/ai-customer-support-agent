import os
from openrouter import OpenRouter


def generate_response(messages: list[dict[str, str]]) -> str:

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not configured")

    system_message = {
        "role": "system",
        "content": (
            "You are a professional customer support assistant. "
            "Be helpful, clear, and concise. "
            "Never invent customer or order information."
        )
    }

    with OpenRouter(api_key=api_key) as client:

        response = client.chat.send(
            model="openai/gpt-4o-mini",
            messages=[system_message, *messages],
            stream=False
        )

    answer = response.choices[0].message.content

    if not answer:
        raise RuntimeError("The model returned an empty response")

    return answer
