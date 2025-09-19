from app.services.client_manager import client_manager
from .base import LLMClient, APIConnectionError

@client_manager.register_client("failing")
class FailingClient(LLMClient):
    """
    Клієнт, що імітує помилку підключення до API.
    Створений для демонстрації обробки помилок.
    """
    async def generate(self, prompt: str) -> dict:
        """Завжди викликає помилку підключення."""
        raise APIConnectionError("Імітація помилки: API недоступне.")