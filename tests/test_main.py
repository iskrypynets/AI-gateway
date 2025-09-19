import pytest
from fastapi.testclient import TestClient
from fastapi import status

from app.main import app
from app.services.client_manager import client_manager, ClientNotFoundError
# Import the client to register it with the manager for testing
from app.clients import failing_client


client = TestClient(app)

def test_health_check():
    """Tests the /health endpoint."""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}


def test_generate_success_mock_client():
    """Tests a successful request to /generate with the mock client."""
    request_data = {"client_name": "mock_client", "prompt": "Hello, world!"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_200_OK
    response_json = response.json()
    assert "result" in response_json
    assert response_json["result"]["model"] == "mock-model-v1"
    assert response_json["result"]["response"] == "This is a mock response to your request: 'Hello, world!'"


def test_generate_client_not_found():
    """Tests the case where the client is not found."""
    request_data = {"client_name": "non_existent_client", "prompt": "test"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    response_json = response.json()
    assert "detail" in response_json
    assert "Client 'non_existent_client' not found" in response_json["detail"]


def test_generate_validation_error():
    """Tests a validation error (missing prompt)."""
    request_data = {"client_name": "mock_client"}  # 'prompt' is missing
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_generate_api_connection_error():
    """Tests the case where the external API is unavailable (503)."""
    request_data = {"client_name": "failing", "prompt": "test"}
    response = client.post("/generate", json=request_data)

    assert response.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
    response_json = response.json()
    assert "detail" in response_json
    assert "External service is temporarily unavailable" in response_json["detail"]

def test_client_manager_get_client_raises_error():
    """Tests that ClientManager raises an exception for a non-existent client."""
    with pytest.raises(ClientNotFoundError) as excinfo:
        client_manager.get_client("non_existent_client")
    assert "Client 'non_existent_client' not found" in str(excinfo.value)
