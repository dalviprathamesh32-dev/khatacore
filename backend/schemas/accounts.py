from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field , EmailStr


class AccountCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password : str
    initial_deposit: Decimal = Field(default=Decimal("0.00"), ge=0 , decimal_places=2)


class AccountUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None


class AccountResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    balance: Decimal
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

