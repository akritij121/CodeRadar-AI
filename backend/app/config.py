import os
from dotenv import load_dotenv

load_dotenv()
load_dotenv("../.env")

class Settings:
    PROJECT_NAME: str = "CodeRadar AI"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./coderadar.db")

settings = Settings()

