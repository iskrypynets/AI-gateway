from app.services.client_manager import client_manager
from .base import LLMClient, APIConnectionError

@client_manager.register_client("failing")
class FailingClient(LLMClient):
    """
    A client that simulates an API connection error.
    Created to demonstrate error handling.
    """
    async def generate(self, prompt: str) -> dict:
        """Always raises a connection error."""
        raise APIConnectionError("Simulating an error: API is unavailable.")