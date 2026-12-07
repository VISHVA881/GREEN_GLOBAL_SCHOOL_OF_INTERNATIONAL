from fastapi import HTTPException

from core import config
from services.clients import check_exists


def check_class_teacher(db, data, user):
    if data.get("class_teacher_id"):
        check_exists(config.TEACHER_URL, "teachers", data["class_teacher_id"], user)


def check_class_teacher_update(db, item, data, user):
    check_class_teacher(db, data, user)


def check_teacher(db, data, user):
    if data.get("teacher_id"):
        check_exists(config.TEACHER_URL, "teachers", data["teacher_id"], user)


def check_teacher_update(db, item, data, user):
    check_teacher(db, data, user)


def check_times(db, data, user):
    if data["end_time"] <= data["start_time"]:
        raise HTTPException(400, "end_time must be after start_time")


def check_times_update(db, item, data, user):
    check_times(db, {
        "start_time": data.get("start_time", item.start_time),
        "end_time": data.get("end_time", item.end_time),
    }, user)
