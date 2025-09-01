from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Transaction
from ..schemas import TransactionCreate, TransactionUpdate, TransactionOut
from ..deps import get_current_user
from ..models import User

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.get("/", response_model=List[TransactionOut])
def list_transactions(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
	return db.query(Transaction).filter(Transaction.user_id == current_user.id).order_by(Transaction.occurred_at.desc()).all()


@router.post("/", response_model=TransactionOut, status_code=201)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
	txn = Transaction(
		user_id=current_user.id,
		amount=payload.amount,
		description=payload.description or "",
		category=payload.category or "uncategorized",
		occurred_at=payload.occurred_at,
	)
	db.add(txn)
	db.commit()
	db.refresh(txn)
	return txn


@router.get("/{transaction_id}", response_model=TransactionOut)
def get_transaction(transaction_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
	txn = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == current_user.id).first()
	if not txn:
		raise HTTPException(status_code=404, detail="Transaction not found")
	return txn


@router.put("/{transaction_id}", response_model=TransactionOut)
@router.patch("/{transaction_id}", response_model=TransactionOut)
def update_transaction(transaction_id: int, payload: TransactionUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
	txn = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == current_user.id).first()
	if not txn:
		raise HTTPException(status_code=404, detail="Transaction not found")
	if payload.amount is not None:
		txn.amount = payload.amount
	if payload.description is not None:
		txn.description = payload.description
	if payload.category is not None:
		txn.category = payload.category
	if payload.occurred_at is not None:
		txn.occurred_at = payload.occurred_at
	db.commit()
	db.refresh(txn)
	return txn


@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
	txn = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == current_user.id).first()
	if not txn:
		return
	db.delete(txn)
	db.commit()
	return 