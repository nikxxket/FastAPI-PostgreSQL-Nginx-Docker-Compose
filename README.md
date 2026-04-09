 🐳 FastAPI + PostgreSQL + Nginx + Docker Compose

Учебный проект, демонстрирующий поднятие полноценного веб-приложения с помощью Docker Compose. 

Сервисы:
1) FastAPI – бэкенд (Python 3.11);
2) PostgreSQL – база данных (Postgres 15 Alpine);
3) Nginx – обратный прокси-сервер (Alpine).

Все компоненты общаются через изолированную сеть Docker и легко разворачиваются одной командой.

Используемые технологии:
1) Python 3.11 + FastAPI;
2) PostgreSQL 15 + asyncpg;
3) Nginx (reverse proxy);
4) Docker & Docker Compose;
5) Uvicorn (ASGI сервер).

📁 Структура проекта
.
├── docker-compose.yml # Оркестрация сервисов
├── nginx.conf # Проксирование запросов на FastAPI
└── fastapi/
├── Dockerfile # Сборка образа приложения
├── requirements.txt # Зависимости Python
└── app.py # Код FastAPI + работа с БД

