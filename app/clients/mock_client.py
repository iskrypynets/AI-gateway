from app.services.client_manager import client_manager
from .base import LLMClient

@client_manager.register_client("mock_client")
class MockClient(LLMClient):
    """
    A mock client that returns a static response.
    Ideal for testing without making real API calls.
    """
    async def generate(self, prompt: str) -> dict:
        """Simulates response generation."""
        return {
            "model": "mock-model-v1",
            "response": f"This is a mock response to your request: '{prompt}'"
        }
