from fastapi import APIRouter

from api import teacher, teacher_qualification

router = APIRouter()
router.include_router(teacher.router)
router.include_router(teacher_qualification.router)
