FROM python:3.14

# Устанавливаем переменные окружения для Python
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Создаем виртуальное окружение
RUN python -m venv /opt/venv

# Активируем виртуальное окружение
ENV PATH="/opt/venv/bin:$PATH"

# Устанавливаем pip и обновляем его
RUN pip install --upgrade pip setuptools wheel

# Создаем рабочую директорию
WORKDIR /workspace

# Копируем requirements файл
COPY requirements.txt .

# Устанавливаем зависимости Python
RUN pip install -r requirements.txt

# Копируем весь проект
COPY . .

# Создаем директории для статики и медиа
RUN mkdir -p static media

# Команда по умолчанию
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "WebMap.wsgi:application"]