# --- Builder Stage ---
# This stage installs dependencies into a separate directory
FROM python:3.9-slim as builder

WORKDIR /app

RUN pip install --upgrade pip

# Copy setup.py to leverage Docker cache for dependencies
COPY setup.py .

# Install dependencies to a separate directory for easy copying later
RUN pip install --prefix=/install .


# --- Runner Stage ---
# This stage creates the final, clean image
FROM python:3.9-slim

WORKDIR /app

# Copy installed packages from the 'builder' stage
COPY --from=builder /install /usr/local

# Copy the application code
COPY app/ ./app

EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]