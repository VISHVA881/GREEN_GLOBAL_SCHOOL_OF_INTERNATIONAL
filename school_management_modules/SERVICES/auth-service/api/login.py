from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from core import config, security
from dependencies.database import get_db
from models import RefreshToken, Role, User
from schemas.login import RefreshRequest, TokenOut

router = APIRouter(tags=["Login"])


def issue_tokens(db: Session, user: User) -> dict:
    role = db.get(Role, user.role_id)
    refresh = security.new_refresh_token()
    db.add(RefreshToken(
        user_id=user.id,
        token_hash=security.hash_token(refresh),
        expires_at=datetime.now() + timedelta(days=config.REFRESH_TOKEN_DAYS),
    ))
    db.commit()
    return {
        "access_token": security.create_access_token(user.id, role.name),
        "refresh_token": refresh,
        "token_type": "bearer",
    }


@router.post("/login", response_model=TokenOut)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.username == form.username))
    if not user or not user.is_active or not security.verify_password(form.password, user.password_hash):
        raise HTTPException(401, "Wrong username or password")
    user.last_login = datetime.now()
    return issue_tokens(db, user)


@router.post("/refresh", response_model=TokenOut)
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)):
    token = db.scalar(
        select(RefreshToken)
        .where(RefreshToken.token_hash == security.hash_token(payload.refresh_token))
        .with_for_update()
    )
    if not token or token.is_revoked or token.expires_at < datetime.now():
        raise HTTPException(401, "Invalid or expired refresh token")
    user = db.get(User, token.user_id)
    if not user.is_active:
        raise HTTPException(401, "Account is disabled")
    token.is_revoked = True  # each refresh token works only once
    return issue_tokens(db, user)


@router.post("/logout", status_code=204)
def logout(payload: RefreshRequest, db: Session = Depends(get_db)):
    db.execute(
        update(RefreshToken)
        .where(RefreshToken.token_hash == security.hash_token(payload.refresh_token))
        .values(is_revoked=True)
    )
    db.commit()
