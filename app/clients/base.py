from abc import ABC, abstractmethod

class APIConnectionError(Exception):
    """Виняток, що виникає при помилці підключення до зовнішнього API."""
    pass
class LLMClient(ABC):
    """Абстрактний базовий клас для всіх LLM клієнтів."""

    @abstractmethod
    async def generate(self, prompt: str) -> dict:
        """
        Генерує відповідь від LLM на основі заданого промпту.

        Args:
            prompt: Текстовий промпт для моделі.

        Returns:
            Словник з відповіддю від LLM.
        """
        pass
