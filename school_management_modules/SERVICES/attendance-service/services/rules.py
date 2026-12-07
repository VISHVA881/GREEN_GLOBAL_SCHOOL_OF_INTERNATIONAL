from datetime import date, datetime

from fastapi import HTTPException

from core import config
from services.clients import check_exists, get_my_profile


def not_in_future(day: date):
    if day > date.today():
        raise HTTPException(400, "Attendance date cannot be in the future")


def teacher_id_for(data, user) -> int:
    """Teachers are recorded automatically. An admin must say which teacher."""
    if user["role"] == "teacher":
        return get_my_profile(config.TEACHER_URL, "teachers", user)["id"]
    if not data.get("marked_by"):
        raise HTTPException(400, "Admin must send marked_by (a teacher ID)")
    check_exists(config.TEACHER_URL, "teachers", data["marked_by"], user)
    return data["marked_by"]


def new_student_attendance(db, data, user):
    not_in_future(data["attendance_date"])
    check_exists(config.STUDENT_URL, "students", data["student_id"], user)
    check_exists(config.COURSE_URL, "classes", data["class_id"], user)
    data["marked_by"] = teacher_id_for(data, user)


def new_teacher_attendance(db, data, user):
    not_in_future(data["attendance_date"])
    check_exists(config.TEACHER_URL, "teachers", data["teacher_id"], user)


def new_leave(db, data, user):
    if data["to_date"] < data["from_date"]:
        raise HTTPException(400, "to_date cannot be before from_date")
    data["user_id"] = user["id"]


def decide_leave(item, status: str, user: dict) -> dict:
    if item.status != "pending":
        raise HTTPException(400, "This request has already been decided")
    return {"status": status, "approved_by": user["id"], "approved_at": datetime.now()}
