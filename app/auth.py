import os
import secrets

from fastapi import Header, HTTPException, status

API_KEY = os.getenv("API_KEY")


def _get_api_key() -> str | None:
    return API_KEY or os.getenv("API_KEY")


def verify_api_key(x_api_key: str = Header(...)):
    expected = _get_api_key()
    if not expected:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API_KEY is not configured",
        )
    if not secrets.compare_digest(x_api_key, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
    return x_api_key
