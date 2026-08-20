from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/esu_transformation_db"
    TRANSFORM_SCRIPTS_PATH: str = str(Path(__file__).parent / "transform_scripts")
    PORT: int = 8003

    class Config:
        env_file = ".env"


settings = Settings()
