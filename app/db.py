from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Читаем строку подключения из переменной окружения (для локального теста можно прописать прямо)
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://admin:admin@wallet:5432/wallet"
)

# Создаём движок SQLAlchemy
engine = create_engine(DATABASE_URL, echo=True, future=True)

# Сессии для работы с БД
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Базовый класс для моделей
Base = declarative_base()

# Функция для получения сессии (используется в эндпоинтах)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()