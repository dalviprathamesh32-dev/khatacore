from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session

from backend.services.acc_service import create_acc , check_acc_by_id
from backend.schemas.accounts import AccountResponse, AccountCreate
from backend.db import get_db


router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.post("/", response_model=AccountResponse , status_code=status.HTTP_201_CREATED)
def create_acc_route (userinput : AccountCreate , db : Session = Depends(get_db)):
    try :
        account = create_acc(db , userinput)
        return account
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )

@router.get("/{account_id}", response_model=AccountResponse)
def get_acc (account_id : int , db : Session = Depends(get_db)):
    account = check_acc_by_id(db ,account_id)
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found"
        )
    return account




