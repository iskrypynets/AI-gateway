from abc import ABC, abstractmethod

class APIConnectionError(Exception):
    """Exception raised for errors in connecting to an external API."""
    pass
class LLMClient(ABC):
    """Abstract base class for all LLM clients."""

    @abstractmethod
    async def generate(self, prompt: str) -> dict:
        """
        Generates a response from the LLM based on the given prompt.

        Args:
            prompt: The text prompt for the model.

        Returns:
            A dictionary with the response from the LLM.
        """
        pass
