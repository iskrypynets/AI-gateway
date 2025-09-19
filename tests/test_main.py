import pytest
from fastapi.testclient import TestClient
from fastapi import status

from app.main import app
from app.services.client_manager import client_manager, ClientNotFoundError
# Імпортуємо клієнт, щоб він зареєструвався в менеджері для тестування
from app.clients import failing_client


client = TestClient(app)

def test_health_check():
    """Тестує ендпоінт /health."""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}


def test_generate_success_mock_client():
    """Тестує успішний запит до /generate з mock клієнтом."""
    request_data = {"client_name": "mock", "prompt": "Hello, world!"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_200_OK
    response_json = response.json()
    assert "result" in response_json
    assert response_json["result"]["model"] == "mock-model-v1"
    assert "Hello, world!" in response_json["result"]["response"]


def test_generate_client_not_found():
    """Тестує випадок, коли клієнт не знайдений."""
    request_data = {"client_name": "non_existent_client", "prompt": "test"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    response_json = response.json()
    assert "detail" in response_json
    assert "Клієнт 'non_existent_client' не знайдений" in response_json["detail"]


def test_generate_validation_error():
    """Тестує помилку валідації (відсутній prompt)."""
    request_data = {"client_name": "mock"}  # 'prompt' is missing
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


def test_generate_api_connection_error():
    """Тестує випадок, коли зовнішнє API недоступне (503)."""
    request_data = {"client_name": "failing", "prompt": "test"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
    response_json = response.json()
    assert "detail" in response_json
    assert "Зовнішній сервіс тимчасово недоступний" in response_json["detail"]

def test_client_manager_get_client_raises_error():
    """Тестує, що ClientManager викликає виняток для неіснуючого клієнта."""
    with pytest.raises(ClientNotFoundError) as excinfo:
        client_manager.get_client("non_existent_client")
    assert "Клієнт 'non_existent_client' не знайдений" in str(excinfo.value)
