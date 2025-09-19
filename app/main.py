from fastapi import FastAPI, HTTPException, status
from app.schemas import GenerateRequest, GenerateResponse
from app.services.client_manager import client_manager, ClientNotFoundError
from app.logger import logger
from app.clients.base import APIConnectionError
from app.config import settings
import importlib

def load_configured_clients():
    """
    Dynamically imports client modules listed in the settings.
    This triggers their registration in the ClientManager.
    """
    logger.info(f"Loading clients defined in configuration: {settings.ENABLED_CLIENTS}")
    for module_name in settings.ENABLED_CLIENTS:
        try:
            importlib.import_module(f"app.clients.{module_name}")
        except ImportError:
            logger.error(
                f"Failed to load client module '{module_name}'. "
                f"Check if 'app/clients/{module_name}.py' exists and check the ENABLED_CLIENTS setting."
            )

# Load clients on application startup
load_configured_clients()

app = FastAPI(
    title="AI Gateway",
    description="A gateway service for working with various LLM APIs.",
    version="1.0.0"
)

@app.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest):
    """
    Accepts a prompt and a client name, and returns the generated LLM response.
    """
    logger.info(f"Received request for /generate for client: '{request.client_name}'")
    try:
        # 1. Get the required client through the factory
        llm_client = client_manager.get_client(request.client_name)

        # 2. Call the generation method
        response_data = await llm_client.generate(request.prompt)
        
        logger.info(f"Client '{request.client_name}' successfully generated a response.")
        # 3. Return the result in the required format
        return GenerateResponse(result=response_data)

    except ClientNotFoundError as e:
        logger.warning(f"Attempted to use a non-existent client: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except APIConnectionError as e:
        logger.error(f"API connection error for client '{request.client_name}': {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"External service is temporarily unavailable: {e}",
        )
    except Exception as e:
        # General handling of other possible errors (e.g., API error)
        # logger.exception automatically adds exception info and stack trace
        logger.exception(
            f"An unexpected error occurred while processing the request for client '{request.client_name}'"
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal server error occurred. Please check the logs."
        )

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "ok"}
