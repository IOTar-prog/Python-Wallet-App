# 🪙 Wallet Service

Wallet Service — это REST API для управления кошельками пользователей.
Сервис позволяет создавать кошельки, получать информацию о балансе и изменять его.
Проект построен на FastAPI, SQLAlchemy и PostgreSQL с использованием Alembic для миграций и pydantic для валидации данных.

### Стек технологий:

- Python 3.10+
- FastAPI
- SQLAlchemy ORM
- Pydantic
- PostgreSQL
- Alembic (миграции БД)
- Docker / Docker Compose

### 📁 Структура проекта

>wallet/  
>  app/  
>    api/  
>    wallets.py         # Маршруты API  
>    models.py          # SQLAlchemy-модели  
>    db.py              # Подключение к БД и инициализация  
>    main.py            # Точка входа FastAPI-приложения  
>  alembic/         # Конфигурация и миграции Alembic  
>    versions/          # Автоматически сгенерированные миграции  
>    env.py  
>  Dockerfile  
>  docker-compose.yml  
>  alembic.ini  
>  README.md  

### ⚙️ Установка и запуск через Docker

Собрать и запустить контейнеры:
* *docker-compose up --build* 


После запуска API будет доступен по адресу:
* *http://localhost:8000/docs* 

### 🔁 Миграции Alembic

Создать новую миграцию:
* *alembic revision --autogenerate -m "init wallet table"*  
  

Применить миграции:
* *alembic upgrade head*  
  

Проверить текущую версию:
* *alembic current*  
  
### 📡 Пример API-запросов:

**Создать кошелёк:**
_POST /wallets/
Content-Type: application/json
{
  "uuid": "user-123"
}_



**Получить баланс:**
_GET /wallets/user-123_




**Пополнить баланс:**
_PATCH /wallets/user-123
{
  "amount": 100.50
}_

