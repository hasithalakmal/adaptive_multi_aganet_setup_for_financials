from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/esu_file_manager_db"
    FILE_STORE_PATH: str = str(Path(__file__).parent / "file_store")
    PORT: int = 8001

    class Config:
        env_file = ".env"


settings = Settings()
