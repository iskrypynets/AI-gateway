from setuptools import setup, find_packages

install_requires = [
    "fastapi",
    "uvicorn[standard]",
    "pydantic",
    "pydantic-settings",
]

test_requires = [
    "pytest",
    "httpx", # Required for TestClient
]

setup(
    name="ai_gateway",
    version="1.0.0",
    description="A gateway service for working with various LLM APIs.",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=install_requires,
    extras_require={
        "test": test_requires,
    },
)