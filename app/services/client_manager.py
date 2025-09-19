from typing import Type
from app.clients.base import LLMClient
from app.logger import logger

class ClientNotFoundError(Exception):
    """Exception raised when a client is not found."""
    pass

class ClientManager:
    """A factory for creating and managing LLM clients."""

    def __init__(self):
        self._clients = {}

    def register_client(self, name: str):
        """A decorator to register a new client class."""
        def decorator(client_class: Type[LLMClient]):
            logger.info(f"Registering client: '{name}' -> {client_class.__name__}")
            self._clients[name] = client_class
            return client_class
        return decorator

    def get_client(self, name: str) -> LLMClient:
        """
        Gets a client instance by its name.

        Args:
            name: The name of the client to retrieve.

        Returns:
            An instance of a class that implements LLMClient.

        Raises:
            ClientNotFoundError: If a client with that name is not registered.
        """
        client_class = self._clients.get(name)
        if not client_class:
            raise ClientNotFoundError(f"Client '{name}' not found. Available clients: {list(self._clients.keys())}")

        # Create and return a new client instance
        return client_class()

# Create a single manager instance for the entire application
client_manager = ClientManager()
