from pydantic import BaseModel
from enum import Enum

class OperationType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"

class WalletOperation(BaseModel):
    operation_type: OperationType
    amount: float

class WalletResponse(BaseModel):
    uuid: str
    balance: float