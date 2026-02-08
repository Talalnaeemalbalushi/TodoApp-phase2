import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from the backend directory
_env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_env_path)


class Settings:
    def __init__(self) -> None:
        self.DATABASE_URL = self._require("DATABASE_URL")
        self.BETTER_AUTH_SECRET = self._require("BETTER_AUTH_SECRET")
        self.FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

    @staticmethod
    def _require(name: str) -> str:
        value = os.getenv(name)
        if not value:
            raise ValueError(
                f"Missing required environment variable: {name}. "
                f"Copy .env.example to .env and fill in the values."
            )
        return value


settings = Settings()
