from pydantic import BaseModel

class Settings(BaseModel):
    PROJECT_NAME: str = "NéroviaFlow MVP"
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 30
    DATABASE_URL: str = "postgresql://admin:password@localhost:5432/neroviaflow_db"

settings = Settings()
