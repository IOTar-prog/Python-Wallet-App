from fastapi import FastAPI
from app.api import wallets

app = FastAPI(title="Wallet Service")

app.include_router(wallets.router)


