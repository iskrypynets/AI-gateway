from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional

class Settings(BaseSettings):
    """
    Class for managing application settings.
    Automatically reads variables from the .env file.
    """
    # Example setting for the OpenAI API key.
    # Your .env file should contain the variable OPENAI_API_KEY="sk-..."
    OPENAI_API_KEY: Optional[str] = None

    # List of clients to load on startup.
    # Names correspond to filenames in app/clients without the .py extension.
    # Can be overridden via an environment variable, e.g.:
    # ENABLED_CLIENTS='["mock_client", "openai_client"]'
    ENABLED_CLIENTS: List[str] = ["mock_client"]

    # Specify that variables should be loaded from the .env file
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

# Create a single settings instance for the entire application
settings = Settings()