import httpx

class ChatService:
    def __init__(self):
        self.base_url = "http://localhost:11434/api/chat"
        self.model = "llama3.2:3b"  # Replace with your local Ollama model name

    async def chat(self, message: str) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful assistant. Format all responses in clean ATX Markdown: "
                        "use `#` or `##` for headings (never `===` or `---` underlines), `-` for bullet lists, "
                        "**bold** for key terms, and fenced code blocks with language tags."
                    ),
                },
                {"role": "user", "content": message},
            ],
            "stream": False,
        }

        async with httpx.AsyncClient(timeout=60.0) as client:
         response = await client.post(self.base_url, json=payload)
        if response.status_code != 200:
         raise RuntimeError(f"Ollama error ({response.status_code}): {response.text}")
        data = response.json()
        return data["message"]["content"]


chat_service = ChatService()
