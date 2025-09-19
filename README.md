# AI Gateway

This is a FastAPI service that implements a flexible gateway for interacting with various LLM APIs. The architecture is based on the Factory Method pattern with a registration mechanism, allowing for easy addition of new clients via configuration without modifying existing code.

## Core Features

*   **Single Endpoint**: `/generate` to access different LLMs.
*   **Dynamic Client Selection**: Ability to choose an LLM client by name in the request.
*   **Easy Extensibility**: New clients are added by creating a new file and updating the configuration.
*   **`.env` Configuration**: Securely store API keys and settings.
*   **Tests**: A suite of tests using `pytest` to ensure reliability.
*   **Logging**: Informative logging of requests and errors.
*   **Error Handling**: Graceful handling of errors, such as unavailable external APIs (returns 503 Service Unavailable).

## Installation and Running

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd AI-gateway
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install .
    ```

4.  **Set up configuration:**
    Create a `.env` file by copying `.env.example` and add the necessary API keys.
    ```bash
    cp .env.example .env
    ```
    Example `.env`:
    ```
    # List of clients to load (filenames in app/clients)
    ENABLED_CLIENTS=["mock_client", "failing_client"]

    # Example key for OpenAI
    # OPENAI_API_KEY="sk-..."
    ```

5.  **Run the service:**
    ```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000
    ```
    The service will be available at `http://localhost:8000`. API documentation is at `http://localhost:8000/docs`.

## API Usage

The service provides a single endpoint to interact with the configured LLM clients.

### Request

*   **Endpoint**: `POST /generate`
*   **Body**:
    ```json
    {
      "client_name": "string",
      "prompt": "string"
    }
    ```
    *   `client_name` (required): The name of the registered client (e.g., `"mock_client"`).
    *   `prompt` (required): The input prompt for the model.

### Responses

*   **`200 OK`**: On success, the body contains the model's response (the exact structure may vary by client).
    ```json
    { "result": { "response": "Generated text from the model..." } }
    ```
*   **`404 Not Found`**: Returned if the requested `client_name` does not exist.
*   **`503 Service Unavailable`**: Returned if the external LLM API fails.

## Running with Docker

1.  **Build the Docker image:**
    ```bash
    docker build -t ai-gateway .
    ```

2.  **Run the container:**
    You need to pass your settings via a `.env` file to run the container.
    ```bash
    docker run -d --name ai-gateway-app -p 8000:8000 --env-file .env ai-gateway
    ```
    The service will be available at `http://localhost:8000`.

    **Note:** If you get an error that the container name is already in use, you need to stop and remove the old container before running a new one:
    ```bash
    docker stop ai-gateway-app
    docker rm ai-gateway-app
    ```
    Then, run the `docker run` command again.

3.  **Test the service with a sample request:**
    You can send a request to the `mock_client` using `curl`:
    ```bash
    curl -X 'POST' \
      'http://localhost:8000/generate' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{
      "client_name": "mock_client",
      "prompt": "Hello from Docker!"
    }'
    ```
    You should receive a mock response from the service.


## Development and Testing

For development and running tests, install the project in editable mode with extra dependencies.

1.  **Set up the environment** (steps 1-2 from the instructions above).

2.  **Install development dependencies:**
    ```bash
    pip install -e .[test]
    ```

3.  **Run tests:**
    ```bash
    pytest
    ```
    or
    ```bash
    python -m pytest
    ```

## How to Add a New Client

1.  Create a new file in the `app/clients/` directory, for example, `my_new_client.py`.
2.  In it, implement a class that inherits from `LLMClient` from `app.clients.base`.
3.  Register your client using the `@client_manager.register_client("my_new_name")` decorator.
4.  Add the filename (`my_new_client`) and, if necessary, API keys to your `.env` file.
    ```diff
    - ENABLED_CLIENTS=["mock_client", "failing_client"]
    + ENABLED_CLIENTS=["mock_client", "failing_client", "my_new_client"]
    + MY_NEW_API_KEY="secret-key"
    ```
5.  Restart the service. The new client will be available for use.
