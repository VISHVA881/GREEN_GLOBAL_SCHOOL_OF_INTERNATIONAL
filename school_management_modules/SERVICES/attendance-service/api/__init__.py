from fastapi import APIRouter

from api import student_attendance, teacher_attendance, leave_request

router = APIRouter()
router.include_router(student_attendance.router)
router.include_router(teacher_attendance.router)
router.include_router(leave_request.router)
