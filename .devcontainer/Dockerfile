# Используем Ubuntu как базовый образ для разработки
# FROM ubuntu:22.04
FROM mcr.microsoft.com/devcontainers/python:3.14

# Устанавливаем переменные окружения
ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /workspace

# Устанавливаем глобальные Python пакеты для разработки
RUN pip install \
    django \
    djangorestframework \
    psycopg2-binary \
    ipython \
    pytest \
    black \
    flake8 \
    isort \
    python-dotenv

