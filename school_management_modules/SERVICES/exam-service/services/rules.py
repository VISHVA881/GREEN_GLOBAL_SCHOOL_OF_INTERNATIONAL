from fastapi import HTTPException
from sqlalchemy import func, select

from core import config
from models import ExamSchedule, GradeScale, Mark
from services.clients import check_exists, get_my_profile


def check_exam_dates(db, data, user):
    start, end = data.get("start_date"), data.get("end_date")
    if start and end and end < start:
        raise HTTPException(400, "end_date cannot be before start_date")


def check_exam_dates_update(db, item, data, user):
    check_exam_dates(db, {
        "start_date": data.get("start_date", item.start_date),
        "end_date": data.get("end_date", item.end_date),
    }, user)


def new_schedule(db, data, user):
    if data["pass_marks"] > data["max_marks"]:
        raise HTTPException(400, "pass_marks cannot be more than max_marks")
    check_exists(config.COURSE_URL, "classes", data["class_id"], user)
    check_exists(config.COURSE_URL, "subjects", data["subject_id"], user)


def edit_schedule(db, item, data, user):
    new_schedule(db, {
        "pass_marks": data.get("pass_marks", item.pass_marks),
        "max_marks": data.get("max_marks", item.max_marks),
        "class_id": data.get("class_id", item.class_id),
        "subject_id": data.get("subject_id", item.subject_id),
    }, user)
    highest = db.scalar(select(func.max(Mark.marks_obtained)).where(Mark.exam_schedule_id == item.id))
    if highest is not None and data.get("max_marks", item.max_marks) < highest:
        raise HTTPException(400, "max_marks is lower than marks already entered")


def teacher_id_for(data, user) -> int:
    if user["role"] == "teacher":
        return get_my_profile(config.TEACHER_URL, "teachers", user)["id"]
    if not data.get("entered_by"):
        raise HTTPException(400, "Admin must send entered_by (a teacher ID)")
    check_exists(config.TEACHER_URL, "teachers", data["entered_by"], user)
    return data["entered_by"]


def check_score(db, schedule_id, obtained, is_absent):
    schedule = db.get(ExamSchedule, schedule_id)
    if schedule is None:
        raise HTTPException(404, "ExamSchedule not found")
    if is_absent and obtained is not None:
        raise HTTPException(400, "An absent student cannot have marks")
    if not is_absent and obtained is None:
        raise HTTPException(400, "Send marks_obtained, or set is_absent to true")
    if obtained is not None and obtained > schedule.max_marks:
        raise HTTPException(400, f"Marks cannot be more than {schedule.max_marks}")


def new_mark(db, data, user):
    check_score(db, data["exam_schedule_id"], data.get("marks_obtained"), data.get("is_absent", False))
    check_exists(config.STUDENT_URL, "students", data["student_id"], user)
    data["entered_by"] = teacher_id_for(data, user)


def edit_mark(db, item, data, user):
    absent = data.get("is_absent", item.is_absent)
    if data.get("is_absent") is True:
        data.setdefault("marks_obtained", None)
    check_score(db, item.exam_schedule_id, data.get("marks_obtained", item.marks_obtained), absent)
    if user["role"] == "teacher":
        data["entered_by"] = teacher_id_for(data, user)


def check_scale(db, data, user):
    if data["min_percentage"] > data["max_percentage"] or data["max_percentage"] > 100:
        raise HTTPException(400, "Percentages must satisfy min <= max <= 100")


def check_scale_update(db, item, data, user):
    check_scale(db, {
        "min_percentage": data.get("min_percentage", item.min_percentage),
        "max_percentage": data.get("max_percentage", item.max_percentage),
    }, user)


def find_grade(db, percentage):
    row = db.scalar(
        select(GradeScale)
        .where(GradeScale.min_percentage <= percentage)
        .order_by(GradeScale.min_percentage.desc())
        .limit(1)
    )
    return row.grade if row else None
