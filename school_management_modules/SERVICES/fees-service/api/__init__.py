from fastapi import APIRouter

from api import fee_structure, student_fee, payment

router = APIRouter()
router.include_router(fee_structure.router)
router.include_router(student_fee.router)
router.include_router(payment.router)
