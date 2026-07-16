from dotenv import load_dotenv
import os

load_dotenv()

def get_api_key(name: str) -> str:
    key = os.getenv(name)
    if not key:
        raise EnvironmentError(
            f"Missing env var: {name}. "
            f"Copy .env.example to .env and fill it in."
        )
    return key