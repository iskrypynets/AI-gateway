# --- Builder Stage ---
# Цей етап встановлює залежності в окрему директорію
FROM python:3.9-slim as builder

WORKDIR /app

RUN pip install --upgrade pip

# Копіюємо setup.py для встановлення залежностей, щоб кешувати цей шар
COPY setup.py .

# Встановлюємо залежності в окрему директорію, щоб легко копіювати їх пізніше
RUN pip install --prefix=/install .


# --- Runner Stage ---
# Цей етап створює фінальний, чистий образ
FROM python:3.9-slim

WORKDIR /app

# Копіюємо встановлені пакети з етапу 'builder'
COPY --from=builder /install /usr/local

# Копіюємо код додатку
COPY app/ ./app

EXPOSE 8000

# Запускаємо додаток
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]