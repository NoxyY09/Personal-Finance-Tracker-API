from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
	email: EmailStr
	password: str

	@field_validator("password")
	@classmethod
	def password_len(cls, v: str) -> str:
		if len(v) < 6:
			raise ValueError("Password must be at least 6 characters")
		return v


class UserOut(BaseModel):
	id: int
	email: EmailStr

	class Config:
		from_attributes = True


class Token(BaseModel):
	access_token: str
	token_type: str = "bearer"


class TransactionBase(BaseModel):
	amount: float
	description: Optional[str] = ""
	category: Optional[str] = "uncategorized"
	occurred_at: Optional[datetime] = None


class TransactionCreate(TransactionBase):
	pass


class TransactionUpdate(BaseModel):
	amount: Optional[float] = None
	description: Optional[str] = None
	category: Optional[str] = None
	occurred_at: Optional[datetime] = None


class TransactionOut(TransactionBase):
	id: int
	user_id: int
	occurred_at: datetime

	class Config:
		from_attributes = True 