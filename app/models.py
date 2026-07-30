from decimal import Decimal
from sqlalchemy import Column, String, Numeric
from app.database import Base

class Wallet(Base):
    __tablename__ = "wallets"

    uuid = Column(String, primary_key=True, index=True)
    balance = Column(Numeric(precision=10, scale=2), default=Decimal("0.00"))
