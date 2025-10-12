from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from ..db import get_db
from ..schemas import WalletResponse
from ..crud import get_wallet, update_wallet_balance, create_wallet, delete_wallet, WalletNotFoundError
import uuid

router = APIRouter(prefix="/api/v1/wallets")


@router.get("/{wallet_uuid}", response_model=WalletResponse, tags=["Viewing wallets"], summary="Get wallet")
def wallet_balance(wallet_uuid: str, db: Session = Depends(get_db)):
    wallet = get_wallet(db, wallet_uuid)
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)


def create_uuid(length=36):
    return str(uuid.uuid4().hex[:length])


@router.post("/create_wallet/", tags=["Creating wallets"], summary="Create wallet", description="UUID is generated "
                                                                                                "automatically")
def wallet_create(db: Session = Depends(get_db)):
    try:
        wallet = create_wallet(db, create_uuid())
        return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
    except ValueError as e:
        return HTTPException(status_code=415, detail=str(e))


@router.patch("/deposit/{wallet_uuid}", response_model=WalletResponse, tags=["Modify wallets"], summary="Deposit")
def wallet_deposit(wallet_uuid: str, amount: float, db: Session = Depends(get_db)):
    try:
        wallet = update_wallet_balance(db, wallet_uuid, amount, "DEPOSIT")
        return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
    except ValueError:
        raise HTTPException(status_code=400, detail="Wallet not found")
    except WalletNotFoundError as e:
        raise HTTPException(status_code=404, detail='wallet is not found')


@router.patch("/withdraw/{wallet_uuid}", response_model=WalletResponse, tags=["Modify wallets"], summary="Withdraw")
def wallet_withdraw(wallet_uuid: str, amount: float, db: Session = Depends(get_db)):
    try:
        wallet = update_wallet_balance(db, wallet_uuid, amount, "WITHDRAW")
        return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except WalletNotFoundError as e:
        raise HTTPException(status_code=404, detail='wallet is not found')


@router.delete("/delete/{wallet_uuid}", status_code=204, tags=["Deleting wallets"], summary="deleting")
def wallet_delete(wallet_uuid: str, db: Session = Depends(get_db)):
    try:
        delete_wallet(db, wallet_uuid)
    except WalletNotFoundError as e:
        raise HTTPException(status_code=404, detail='wallet is not found')

    return Response(status_code=204)
