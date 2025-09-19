from app.services.client_manager import client_manager
from .base import LLMClient

@client_manager.register_client("mock")
class MockClient(LLMClient):
    """
    Моковий клієнт, що повертає статичну відповідь.
    Ідеально для тестування без реальних API-дзвінків.
    """
    async def generate(self, prompt: str) -> dict:
        """Імітує генерацію відповіді."""
        return {
            "model": "mock-model-v1",
            "response": f"Це мокова відповідь на ваш запит: '{prompt}'"
        }
