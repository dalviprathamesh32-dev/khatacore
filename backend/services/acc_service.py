from backend.schemas.accounts import AccountCreate , AccountUpdate , AccountResponse
from backend.models.accounts import Account
from backend.core.hashpwd import hash_password , verify_password
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError



def create_acc (db : Session , userinput : AccountCreate) -> Account:

    email_exist = db.query(Account).filter(Account.email == userinput.email).first()
    if email_exist:
        raise ValueError("Email already exist")

    new_acc = Account(
        username = userinput.username,
        email = userinput.email,
        hashed_password = hash_password(userinput.password),
        balance = userinput.initial_deposit
    )

    try :
        db.add(new_acc)
        db.commit()
        db.refresh(new_acc)
    except(IntegrityError) :
        db.rollback()
        raise ValueError("Email already exist")

    return new_acc




def check_acc_by_id (db : Session , id : int) -> Account | None:
    res = db.query(Account).filter(id == Account.id).first()
    return res

