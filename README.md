# Wallet API

Асинхронный API для управления кошельками (FastAPI + SQLAlchemy + PostgreSQL).

## Возможности

- Создание кошелька с балансом 0.00
- Пополнение и снятие средств
- Блокировка строки при операциях (SELECT FOR UPDATE)
- Валидация операций и обработка ошибок

## Стек

- Python 3.9+
- FastAPI
- SQLAlchemy (async)
- PostgreSQL
- Pydantic
- pytest + httpx

## Запуск

1. Создайте файл `.env` в корне и добавьте туда переменные.
2. Запустите через Docker Compose:
   ```bash
   docker compose up --build
