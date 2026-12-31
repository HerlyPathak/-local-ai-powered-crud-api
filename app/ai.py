import httpx

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"


async def ask_ai(question: str):

    payload = {
        "model": "llama3.2",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    async with httpx.AsyncClient(timeout=180.0) as client:

        response = await client.post(
            OLLAMA_URL,
            json=payload
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]
