from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[3]  # rental/
BACKEND_DIR = BASE_DIR / "backend"

# Load DB config directly from CollabHub if present
collab_candidates = [
    BASE_DIR.parent / "CollabHub" / "backend" / ".env",
    BASE_DIR.parent / "Collabhub" / "backend" / ".env",
    BASE_DIR.parent / "COLLABHUB" / "backend" / ".env",
]
for p in collab_candidates:
    if p.exists():
        load_dotenv(p, override=False)
        COLLAB_ENV_PATH = p
        break
else:
    COLLAB_ENV_PATH = collab_candidates[0]

# Load app-local env (allows local overrides like working DATABASE_URL)
load_dotenv(BACKEND_DIR / ".env", override=True)

class Settings:
    PROJECT_NAME: str = "Rental Marketplace MVP"
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mongodb+srv://techlearnersoffl_db_user:CvSFLkjsppObfPBi@cluster0.wic7p6p.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    )
    DB_NAME: str = os.getenv("DB_NAME", "rental_marketplace")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-secret-change-me")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
    CORS_ORIGINS: list[str] = [o.strip() for o in os.getenv("CORS_ORIGINS", "*").split(",") if o.strip()]
    COLLAB_ENV_PATH: str = str(COLLAB_ENV_PATH)

settings = Settings()
