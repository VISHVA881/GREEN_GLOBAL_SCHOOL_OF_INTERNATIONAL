from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from core import config
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import Exam, ExamSchedule, Mark
from services import rules
from services.clients import get_my_profile

router = APIRouter(prefix="/results", tags=["Results"])


def build_result(db: Session, exam: Exam, student_id: int) -> dict:
    rows = db.execute(
        select(Mark, ExamSchedule)
        .join(ExamSchedule, Mark.exam_schedule_id == ExamSchedule.id)
        .where(ExamSchedule.exam_id == exam.id, Mark.student_id == student_id)
    ).all()
    if not rows:
        raise HTTPException(404, "No marks found for this student and exam")

    subjects, total, maximum, passed = [], 0, 0, True
    for mark, schedule in rows:
        score = mark.marks_obtained or 0
        subject_passed = not mark.is_absent and score >= schedule.pass_marks
        total += score
        maximum += schedule.max_marks
        passed = passed and subject_passed
        subjects.append({
            "subject_id": schedule.subject_id,
            "marks_obtained": mark.marks_obtained,
            "max_marks": schedule.max_marks,
            "is_absent": mark.is_absent,
            "passed": subject_passed,
        })
    percentage = round(total * 100 / maximum, 2)
    return {
        "exam": exam.exam_name,
        "student_id": student_id,
        "subjects": subjects,
        "subjects_entered": len(subjects),
        "total": total,
        "maximum": maximum,
        "percentage": percentage,
        "grade": rules.find_grade(db, percentage),
        "result": "pass" if passed else "fail",
    }


def get_exam(db: Session, exam_id: int) -> Exam:
    exam = db.get(Exam, exam_id)
    if exam is None:
        raise HTTPException(404, "Exam not found")
    return exam


@router.get("/me")
def my_result(exam_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles("student"))):
    exam = get_exam(db, exam_id)
    if exam.status != "published":
        raise HTTPException(403, "Results are not published yet")
    student = get_my_profile(config.STUDENT_URL, "students", user)
    return build_result(db, exam, student["id"])


@router.get("/students/{student_id}")
def student_result(
    student_id: int,
    exam_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin", "teacher")),
):
    return build_result(db, get_exam(db, exam_id), student_id)
