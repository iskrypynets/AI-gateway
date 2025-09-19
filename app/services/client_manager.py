from typing import Type
from app.clients.base import LLMClient
from app.logger import logger

class ClientNotFoundError(Exception):
    """Виняток, що виникає, коли клієнт не знайдений."""
    pass

class ClientManager:
    """Фабрика для створення та управління LLM клієнтами."""

    def __init__(self):
        self._clients = {}

    def register_client(self, name: str):
        """Декоратор для реєстрації нового класу клієнта."""
        def decorator(client_class: Type[LLMClient]):
            logger.info(f"Реєстрація клієнта: '{name}' -> {client_class.__name__}")
            self._clients[name] = client_class
            return client_class
        return decorator

    def get_client(self, name: str) -> LLMClient:
        """
        Отримує екземпляр клієнта за його назвою.

        Args:
            name: Назва клієнта для отримання.

        Returns:
            Екземпляр класу, що реалізує LLMClient.

        Raises:
            ClientNotFoundError: Якщо клієнт з такою назвою не зареєстрований.
        """
        client_class = self._clients.get(name)
        if not client_class:
            raise ClientNotFoundError(f"Клієнт '{name}' не знайдений. Доступні клієнти: {list(self._clients.keys())}")

        # Створюємо та повертаємо новий екземпляр клієнта
        return client_class()

# Створюємо єдиний екземпляр менеджера для всього додатку
client_manager = ClientManager()
