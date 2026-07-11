import os
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv


load_dotenv()

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "FASTAPI JWT AUTH"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", 'sqlite:///./auth.db')

    # JWT Settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "sdsgsgsdfsdf3r423sdfsdf")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", 7))
    
    
    class Config:
        env_file = '.env'
        
        
        
settings = Settings()
    
    
    