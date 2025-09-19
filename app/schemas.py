from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    """Request model for the /generate endpoint."""
    client_name: str = Field(
        ...,
        description="The name of the client to process the request. "
                    "Available clients are defined in the service configuration."
    )
    prompt: str = Field(
        ...,
        description="The text prompt for the LLM.",
        min_length=1
    )

class GenerateResponse(BaseModel):
    """Response model for the /generate endpoint."""
    result: dict = Field(
        ...,
        description="A JSON object with the response from the LLM."
    )
