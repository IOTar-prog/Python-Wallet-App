from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..schemas import WalletOperation, WalletResponse
from ..crud import get_wallet, update_wallet_balance, create_wallet

router = APIRouter(prefix="/api/v1/wallets")

@router.post("/create_wallet/{wallet_uuid}")
def wallet_create(wallet_uuid: str, db: Session = Depends(get_db)):
    try:
        wallet = create_wallet(db, wallet_uuid)
        return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
    except ValueError as e:
        return HTTPException(status_code=415, detail=str(e))

@router.post("/{wallet_uuid}/operation", response_model=WalletResponse)
def wallet_operation(wallet_uuid: str, operation: WalletOperation, db: Session = Depends(get_db)):
    try:
        wallet = update_wallet_balance(db, wallet_uuid, operation.amount, operation.operation_type)
        return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{wallet_uuid}", response_model=WalletResponse)
def wallet_balance(wallet_uuid: str, db: Session = Depends(get_db)):
    wallet = get_wallet(db, wallet_uuid)
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    return WalletResponse(uuid=wallet.uuid, balance=wallet.balance)
