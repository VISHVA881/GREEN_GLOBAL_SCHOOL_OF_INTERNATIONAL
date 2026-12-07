from core import config
from services.clients import check_exists


def check_user(db, data, user):
    if data.get("user_id"):
        check_exists(config.AUTH_URL, "users", data["user_id"], user)


def check_user_update(db, item, data, user):
    check_user(db, data, user)


def check_class(db, data, user):
    if data.get("class_id"):
        check_exists(config.COURSE_URL, "classes", data["class_id"], user)


def check_class_update(db, item, data, user):
    check_class(db, data, user)
