import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[2]

ENV_FILE = BASE_DIR / ".env"

load_dotenv(
    dotenv_path=ENV_FILE,
    override=True,
)


DATABASE_URL = os.getenv("DATABASE_URL")
REDIS_URL = os.getenv("REDIS_URL")
CACHE_TTL = int(os.getenv("CACHE_TTL", "300"))


if not DATABASE_URL:
    raise ValueError(
        f"DATABASE_URL is not configured. Checked: {ENV_FILE}"
    )

if not REDIS_URL:
    raise ValueError(
        f"REDIS_URL is not configured. Checked: {ENV_FILE}"
    )