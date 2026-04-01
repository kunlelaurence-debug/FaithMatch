from fastapi import Depends, Header, HTTPException, status

from .config import settings


def require_admin_api_key(x_admin_api_key: str | None = Header(default=None)):
    if x_admin_api_key != settings.admin_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing admin API key.",
        )
    return True
