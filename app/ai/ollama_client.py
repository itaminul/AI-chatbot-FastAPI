import httpx
from app.core.config import settings

class OllamaClient:
    async def chat(self, message: str) -> str:
        url = f"{settings.OLLAMA_BASE_URL}/api/chat"
        payload = {
            "model": settings.LLM_MODEL,
            "messages": [{"role": "user", "content": message}],
            "stream": False,
        }
        headers = {"Content-Type": "application/json"}

        async with httpx.AsyncClient(timeout=settings.OLLAMA_TIMEOUT) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            return data["message"]["content"]
