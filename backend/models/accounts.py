from sqlalchemy import Column, DateTime, Integer, Numeric, String, func
from decimal import Decimal

from backend.db import Base


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255) , nullable=False)
    balance = Column(Numeric(12, 2), nullable=False, default=Decimal(0.00))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)


