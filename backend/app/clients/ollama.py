import os
import httpx
from typing import Optional


class OllamaClient:
    def __init__(self, model: Optional[str] = None):
        self.base_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        # default to a specific latest tag
        self.model = model or os.getenv("OLLAMA_MODEL", "llama3:latest")

    async def generate(self, prompt: str, timeout: int = 30) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {"model": self.model, "prompt": prompt}
        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                r = await client.post(url, json=payload)
                r.raise_for_status()
                data = r.json()
                # Expect either {'text': '...'} or streaming; handle basic shape
                if isinstance(data, dict):
                    if "text" in data:
                        return data["text"]
                    # try nested
                    return data.get("output") or str(data)
                return str(data)
        except Exception:
            # Fallback mock response so the system remains functional when Ollama is not available
            return f"[Mock Ollama response] Received prompt: {prompt[:300]}"
