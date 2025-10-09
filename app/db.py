from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from urllib.parse import urlparse
import re


# Настройка подключения

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@wallet:5432/wallet"
)

Base = declarative_base()
engine = create_engine(DATABASE_URL, echo=True, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


# Проверка и создание БД

def ensure_database_exists():
    # Проверяет наличие БД и создаёт её, если она отсутствует
    parsed = urlparse(DATABASE_URL)
    db_name = parsed.path.lstrip("/")
    base_conn_str = re.sub(r"/[^/]+$", "/", DATABASE_URL)

    try:
        conn = psycopg2.connect(base_conn_str)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s;", (db_name,))
        exists = cur.fetchone()
        if not exists:
            print(f"⚙️  Creating database '{db_name}'...")
            cur.execute(f'CREATE DATABASE "{db_name}"')
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error while checking or creating database: {e}")


# Проверка и создание таблиц

def ensure_tables_exist():
    # Создаёт все таблицы, если они отсутствуют
    try:
        from app import models
        print("Checking and creating missing tables...")
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"Error while creating tables: {e}")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    ensure_database_exists()
    ensure_tables_exist()