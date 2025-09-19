from fastapi import FastAPI, HTTPException, status
from app.schemas import GenerateRequest, GenerateResponse
from app.services.client_manager import client_manager, ClientNotFoundError
from app.logger import logger
from app.clients.base import APIConnectionError
from app.config import settings
import importlib

def load_configured_clients():
    """
    Динамічно імпортує модулі клієнтів, перелічені в налаштуваннях.
    Це запускає їх реєстрацію в ClientManager.
    """
    logger.info(f"Завантаження клієнтів, визначених у конфігурації: {settings.ENABLED_CLIENTS}")
    for module_name in settings.ENABLED_CLIENTS:
        try:
            importlib.import_module(f"app.clients.{module_name}")
        except ImportError:
            logger.error(
                f"Не вдалося завантажити модуль клієнта '{module_name}'. "
                f"Перевірте, чи існує файл 'app/clients/{module_name}.py' та налаштування ENABLED_CLIENTS."
            )

# Завантажуємо клієнтів під час старту додатку
load_configured_clients()

app = FastAPI(
    title="AI Gateway",
    description="Сервіс-шлюз для роботи з різними LLM API.",
    version="1.0.0"
)

@app.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest):
    """
    Приймає промпт та назву клієнта, і повертає згенеровану LLM відповідь.
    """
    logger.info(f"Отримано запит до /generate для клієнта: '{request.client_name}'")
    try:
        # 1. Отримуємо потрібний клієнт через фабрику
        llm_client = client_manager.get_client(request.client_name)

        # 2. Викликаємо метод генерації
        response_data = await llm_client.generate(request.prompt)
        
        logger.info(f"Клієнт '{request.client_name}' успішно згенерував відповідь.")
        # 3. Повертаємо результат у потрібному форматі
        return GenerateResponse(result=response_data)

    except ClientNotFoundError as e:
        logger.warning(f"Спроба використати неіснуючого клієнта: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except APIConnectionError as e:
        logger.error(f"Помилка підключення до API для клієнта '{request.client_name}': {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Зовнішній сервіс тимчасово недоступний: {e}",
        )
    except Exception as e:
        # Загальна обробка інших можливих помилок (наприклад, помилка API)
        # logger.exception автоматично додає інформацію про виняток та stack trace
        logger.exception(
            f"Неочікувана помилка під час обробки запиту для клієнта '{request.client_name}'"
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Виникла внутрішня серверна помилка. Будь ласка, перевірте логи."
        )

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "ok"}
