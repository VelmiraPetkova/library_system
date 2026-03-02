import requests


OLLAMA_BASE_URL = "http://localhost:11434"


class OllamaService:
    """Third-party service wrapper for Ollama / Llama LLM."""

    def __init__(self, model: str = "llama3"):
        self.model = model
        self.url = f"{OLLAMA_BASE_URL}/api/chat"

    def chat(self, user_message: str, system_prompt: str = None) -> str:
        messages = []

        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        messages.append({"role": "user", "content": user_message})

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }

        try:
            response = requests.post(self.url, json=payload, timeout=30)
            response.raise_for_status()
            return response.json()["message"]["content"]
        except requests.exceptions.ConnectionError:
            raise Exception("Ollama service is not running. Start it with: ollama serve")
        except requests.exceptions.Timeout:
            raise Exception("Ollama request timed out.")
        except Exception as e:
            raise Exception(f"LLM error: {str(e)}")


# Singleton instance
llm_service = OllamaService()