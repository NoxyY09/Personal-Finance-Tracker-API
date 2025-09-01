from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
	secret_key: str = Field(default="dev-secret-key")
	access_token_expire_minutes: int = Field(default=60)
	sqlalchemy_database_uri: str = Field(default="sqlite:///./app.db")

	class Config:
		env_file = ".env"


settings = Settings() 