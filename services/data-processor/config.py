from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/esu_data_processor_db"
    FILE_MANAGER_URL: str = "http://localhost:8001"
    VALIDATION_SERVICE_URL: str = "http://localhost:8002"
    TRANSFORMATION_SERVICE_URL: str = "http://localhost:8003"
    FINANCIAL_API_URL: str = "http://localhost:8006"
    PORT: int = 8004

    class Config:
        env_file = ".env"


settings = Settings()
