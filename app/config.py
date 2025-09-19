from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional

class Settings(BaseSettings):
    """
    Клас для управління налаштуваннями додатку.
    Автоматично зчитує змінні з .env файлу.
    """
    # Приклад налаштування для OpenAI API ключа.
    # У вашому .env файлі повинна бути змінна OPENAI_API_KEY="sk-..."
    OPENAI_API_KEY: Optional[str] = None

    # Список клієнтів для завантаження при старті.
    # Імена відповідають іменам файлів у app/clients без .py
    # Можна перевизначити через змінну середовища, наприклад:
    # ENABLED_CLIENTS='["mock_client", "openai_client"]'
    ENABLED_CLIENTS: List[str] = ["mock_client"]

    # Вказуємо, що потрібно завантажувати змінні з файлу .env
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

# Створюємо єдиний екземпляр налаштувань для всього додатку
settings = Settings()