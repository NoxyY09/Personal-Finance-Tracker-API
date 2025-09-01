from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from .db import Base


class User(Base):
	__tablename__ = "users"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
	password_hash: Mapped[str] = mapped_column(String, nullable=False)

	transactions: Mapped[list["Transaction"]] = relationship("Transaction", back_populates="user")


class Transaction(Base):
	__tablename__ = "transactions"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
	amount: Mapped[float] = mapped_column(Float, nullable=False)
	description: Mapped[str] = mapped_column(String, default="")
	occurred_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
	category: Mapped[str] = mapped_column(String, default="uncategorized")

	user: Mapped[User] = relationship("User", back_populates="transactions") 