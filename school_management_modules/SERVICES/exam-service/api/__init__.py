from fastapi import APIRouter

from api import exam, exam_schedule, mark, grade_scale, result

router = APIRouter()
router.include_router(exam.router)
router.include_router(exam_schedule.router)
router.include_router(mark.router)
router.include_router(grade_scale.router)
router.include_router(result.router)
