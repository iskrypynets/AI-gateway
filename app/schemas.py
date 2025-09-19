# /home/gf/Projects/Python/AI-gateway/app/schemas.py
from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    """Модель запиту до ендпоінту /generate."""
    client_name: str = Field(
        ...,
        description="Назва клієнта для обробки запиту. "
                    "Доступні клієнти визначаються в конфігурації сервісу."
    )
    prompt: str = Field(
        ...,
        description="Текстовий промпт для LLM.",
        min_length=1
    )

class GenerateResponse(BaseModel):
    """Модель відповіді від ендпоінту /generate."""
    result: dict = Field(
        ...,
        description="JSON-об'єкт з відповіддю від LLM."
    )
