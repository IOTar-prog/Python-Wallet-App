# 🪙 Wallet Service

Wallet Service — это REST API для управления кошельками пользователей.
Сервис позволяет создавать кошельки, получать информацию о балансе и изменять его.
Проект построен на FastAPI, SQLAlchemy и PostgreSQL с использованием Alembic для миграций.

### Стек технологий:

- Python 3.10+
- FastAPI
- SQLAlchemy ORM
- Pydantic
- PostgreSQL
- Alembic (миграции БД)
- Docker / Docker Compose

### 📁 Структура проекта

wallet/[^1]

  app/[^2]
    api/
    wallets.py             # Маршруты API[^3]
    models.py              # SQLAlchemy-модели[^3]
    db.py                  # Подключение к БД и инициализация[^3]
    main.py                # Точка входа FastAPI-приложения[^3]
    
  alembic/                   # Конфигурация и миграции Alembic [^2]
    versions/              # Автоматически сгенерированные миграции[^3]
    env.py

  Dockerfile[^2]
  docker-compose.yml[^2]
  alembic.ini[^2]
  README.md[^2]

### ⚙️ Установка и запуск через Docker

Собрать и запустить контейнеры:
* *docker-compose up --build* *


После запуска API будет доступен по адресу:
* *http://localhost:8000/docs* *

### 🔁 Миграции Alembic

Создать новую миграцию:
* *alembic revision --autogenerate -m "init wallet table"* *


Применить миграции:
* *alembic upgrade head* *


Проверить текущую версию:
* *alembic current* *

### 📡 Пример API-запросов:

Создать кошелёк
---
POST /wallets/
Content-Type: application/json
{
  "uuid": "user-123"
}
---



Получить баланс
---
GET /wallets/user-123
---



Пополнить баланс
---
PATCH /wallets/user-123
{
  "amount": 100.50
}
---
