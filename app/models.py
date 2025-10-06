from sqlalchemy import Column, String, Integer, Float
from app.db import Base

class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, unique=True, index=True, nullable=False)
    balance = Column(Float, default=0.0)