import hashlib
import secrets
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from core import config


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    data = password.encode()
    if len(data) > 72:  # bcrypt limit
        return False
    try:
        return bcrypt.checkpw(data, password_hash.encode())
    except ValueError:
        return False


def create_access_token(user_id: int, role: str) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=config.ACCESS_TOKEN_MINUTES)
    data = {"sub": str(user_id), "role": role, "exp": expires}
    return jwt.encode(data, config.SECRET_KEY, algorithm=config.ALGORITHM)


def new_refresh_token() -> str:
    return secrets.token_urlsafe(48)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()
