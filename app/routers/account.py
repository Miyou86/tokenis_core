from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.models.account import Account
from app.models.client import Client
from app.schemas.account import AccountCreate, AccountResponse

router = APIRouter(prefix="/accounts", tags=["Accounts"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("", response_model=AccountResponse)
def create_account(account: AccountCreate, db: Session = Depends(get_db)):

    # Validar que el cliente exista
    client = db.query(Client).filter(Client.id == account.client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    db_account = Account(**account.dict())

    db.add(db_account)
    db.commit()
    db.refresh(db_account)

    return db_account


@router.get("", response_model=list[AccountResponse])
def get_accounts(db: Session = Depends(get_db)):
    return db.query(Account).all()
