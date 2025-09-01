from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from .settings import settings


class Base(DeclarativeBase):
	pass


engine = create_engine(
	settings.sqlalchemy_database_uri,
	connect_args={"check_same_thread": False} if settings.sqlalchemy_database_uri.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close() 