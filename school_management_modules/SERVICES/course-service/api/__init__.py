from fastapi import APIRouter

from api import school_class, subject, class_subject, timetable

router = APIRouter()
router.include_router(school_class.router)
router.include_router(subject.router)
router.include_router(class_subject.router)
router.include_router(timetable.router)
