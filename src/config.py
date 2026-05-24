import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def has_openai_key() -> bool:
    key = OPENAI_API_KEY
    return bool(key and key.startswith("sk-") and "your-key" not in key.lower())
