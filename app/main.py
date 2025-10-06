# from fastapi import FastAPI

# app = FastAPI(title="Wallet Service")

# @app.get(path: "/", tags=["Wallet"])
# def root():
#     return {"message": "hello"}

from fastapi import FastAPI
from app.api import wallets

app = FastAPI(title="Wallet Service")

app.include_router(wallets.router)


