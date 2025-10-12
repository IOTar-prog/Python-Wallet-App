from sqlalchemy.orm import Session
from sqlalchemy import select
from .models import Wallet


class WalletNotFoundError(Exception):
    pass


def get_wallet(db: Session, wallet_uuid: str):
    return db.scalar(select(Wallet).where(Wallet.uuid == wallet_uuid))


def create_wallet(db: Session, wallet_uuid: str):
    wallet = Wallet(uuid=wallet_uuid, balance=0)
    db.add(wallet)
    db.commit()
    db.refresh(wallet)
    return wallet


def update_wallet_balance(db: Session, wallet_uuid: str, amount: float, operation: str):
    wallet = get_wallet(db, wallet_uuid)
    if not wallet:
        raise WalletNotFoundError

    if operation == "DEPOSIT":
        wallet.balance += amount
    elif operation == "WITHDRAW":
        if wallet.balance < amount:
            raise ValueError("Insufficient funds")
        wallet.balance -= amount
    else:
        raise ValueError("Unknown operation")

    db.commit()
    db.refresh(wallet)
    return wallet


def delete_wallet(db: Session, wallet_uuid: str):
    wallet = get_wallet(db, wallet_uuid)
    if not wallet:
        raise WalletNotFoundError
    db.delete(wallet)
    db.commit()
    return None
