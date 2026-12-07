import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from core import config

# "Authorize" on every docs page logs in through the auth service
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{config.AUTH_URL}/login")


def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    try:
        data = jwt.decode(
            token,
            config.SECRET_KEY,
            algorithms=[config.ALGORITHM],
            options={"require": ["exp", "sub", "role"]},
        )
        return {"id": int(data["sub"]), "role": data["role"], "token": token}
    except (jwt.InvalidTokenError, ValueError):
        raise HTTPException(401, "Invalid or expired token", {"WWW-Authenticate": "Bearer"})


def require_roles(*roles: str):
    """Allow only these roles. With no roles given, any logged-in user is allowed."""
    def checker(user: dict = Depends(get_current_user)) -> dict:
        if roles and user["role"] not in roles:
            raise HTTPException(403, "You do not have permission")
        return user
    return checker
