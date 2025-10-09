from fastapi import FastAPI
from app.api import wallets
from app.db import init_db

app = FastAPI(title="Wallet Service")


init_db()
app.include_router(wallets.router)


