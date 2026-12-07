from fastapi import APIRouter

from api import role, user, refresh_token, login

router = APIRouter()
router.include_router(role.router)
router.include_router(user.router)
router.include_router(refresh_token.router)
router.include_router(login.router)
