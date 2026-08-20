from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/esu_financial_db"
    PORT: int = 8006

    class Config:
        env_file = ".env"


settings = Settings()
