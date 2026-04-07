# Используем Ubuntu как базовый образ
FROM ubuntu:22.04

# Устанавливаем переменные окружения для Python
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y \
    python3.14 \
    python3.14-dev \
    python3.14-venv \
    python3-pip \
    postgresql-client \
    curl \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Создаем виртуальное окружение
RUN python3.14 -m venv /opt/venv

# Активируем виртуальное окружение
ENV PATH="/opt/venv/bin:$PATH"

# Устанавливаем pip и обновляем его
RUN pip install --upgrade pip setuptools wheel

# Создаем рабочую директорию
WORKDIR /app

# Копируем requirements файл
COPY requirements.txt .

# Устанавливаем зависимости Python
RUN pip install -r requirements.txt

# Копируем весь проект
COPY . .

# Создаем директории для статики и медиа
RUN mkdir -p static media

# Устанавливаем права
RUN chmod +x /app/entrypoint.sh

# Указываем точку входа
ENTRYPOINT ["/app/entrypoint.sh"]

# Команда по умолчанию
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "your_project.wsgi:application"]