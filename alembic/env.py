import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# ---- Вставляем корень проекта в sys.path ----
# alembic/env.py находится в <project_root>/alembic/env.py
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# вставляем в начало, чтобы наш проект имел приоритет
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Для отладки можно временно раскомментировать:
print("ALEMBIC BASE_DIR =", BASE_DIR)
print("FIRST items of sys.path =", sys.path[:5])
print("FILES in BASE_DIR =", os.listdir(BASE_DIR))

# ---- Конфиг Alembic ----
config = context.config
fileConfig(config.config_file_name)

DATABASE_URL= "postgresql+psycopg2://admin:admin@localhost:5432/wallet"

config.set_main_option("sqlalchemy.url", DATABASE_URL)

# ---- Импортируем метаданные вашей модели ----
# Теперь import app.db должен работать, потому что BASE_DIR в sys.path
try:
    from app.db import Base  # <-- надо, чтобы alembic видел metadata
    import app.models  # импортируем модели, чтобы они регистрировались
except Exception as e:
    # Делаем понятный вывод для дебага, если импорт всё ещё падает
    print("ERROR IMPORTING app:", e)
    raise

target_metadata = Base.metadata

# ---- стандартные функции alembic ----
def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
