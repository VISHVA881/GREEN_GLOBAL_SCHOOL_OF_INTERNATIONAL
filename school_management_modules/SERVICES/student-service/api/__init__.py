from fastapi import APIRouter

from api import student, guardian, enrollment

router = APIRouter()
router.include_router(student.router)
router.include_router(guardian.router)
router.include_router(enrollment.router)
