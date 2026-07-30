from pydantic import BaseModel
from decimal import Decimal

class WalletOperation(BaseModel):
    operation_type: str
    amount: Decimal

class WalletBalance(BaseModel):
    balance: Decimal
    
class WalletCreate(BaseModel):
    pass 

class WalletResponse(BaseModel):
    uuid: str
    balance: Decimal
    