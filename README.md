# 🪙 Wallet Service

Wallet Service — это REST API для управления кошельками пользователей.
Сервис позволяет создавать кошельки, получать информацию о балансе и изменять его.
Проект построен на **FastAPI**, **PostgreSQL** и **SQLAlchemy**, с использованием **Alembic** для миграций, а также **Pydantic** для валидации данных.

### Стек технологий:

- Python 3.10+
- FastAPI
- SQLAlchemy ORM
- Pydantic
- PostgreSQL
- Alembic (миграции БД)
- Docker / Docker Compose

### ⚙️ Установка и запуск через Docker

Собрать и запустить контейнеры:
* *docker-compose up --build*

Запуск тестов:
* *docker compose exec web pytest -s -v*



После запуска API будет доступен по адресу:
* *http://localhost:8000/docs* 

### 🔁 Миграции Alembic

Создать новую миграцию:
* *alembic revision --autogenerate -m "init wallet table"*  
  

Применить миграции:
* *alembic upgrade head*  
  

Проверить текущую версию:
* *alembic current*  


