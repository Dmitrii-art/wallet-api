from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database import async_session_maker
from app.models import Wallet
from app.schemas import WalletOperation, WalletBalance, WalletCreate, WalletResponse

router = APIRouter(prefix="/api/v1/wallets", tags=["Wallets"])

async def get_session() -> AsyncSession:
    async with async_session_maker() as session:
        yield session

@router.post("/", response_model=WalletResponse)  
async def create_wallet(session: AsyncSession = Depends(get_session)):
    from uuid import uuid4
    
    new_wallet = Wallet(uuid=str(uuid4()), balance=0.00)
    session.add(new_wallet)
    await session.commit()
    await session.refresh(new_wallet)
    
    # Возвращаем объект, Pydantic сам вытащит поля uuid и balance согласно схеме
    return new_wallet

@router.post("/{wallet_uuid}/operation")
async def operate_wallet(
    wallet_uuid: str, 
    operation: WalletOperation, 
    session: AsyncSession = Depends(get_session)
):
    # 1. Блокируем строку кошелька до конца транзакции
    stmt = select(Wallet).where(Wallet.uuid == wallet_uuid).with_for_update()
    result = await session.execute(stmt)
    wallet = result.scalars().first()

    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")

    from decimal import Decimal
    amount = Decimal(str(operation.amount))

    # 2. Логика
    if operation.operation_type == "DEPOSIT":
        wallet.balance += amount
    elif operation.operation_type == "WITHDRAW":
        if wallet.balance < amount:
            raise HTTPException(status_code=400, detail="Insufficient funds")
        wallet.balance -= amount
    else:
        raise HTTPException(status_code=400, detail="Invalid operation type")

    # 3. Коммит (снятие блокировки произойдет здесь)
    await session.commit()
    
    return WalletBalance(balance=wallet.balance)

@router.get("/{wallet_uuid}", response_model=WalletBalance)
async def get_wallet_balance(
    wallet_uuid: str, 
    session: AsyncSession = Depends(get_session)
):
    result = await session.execute(select(Wallet).where(Wallet.uuid == wallet_uuid))
    wallet = result.scalars().first()

    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")

    return WalletBalance(balance=wallet.balance)
