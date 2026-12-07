from core import config
from services.clients import check_exists


def check_user(db, data, user):
    if data.get("user_id"):
        check_exists(config.AUTH_URL, "users", data["user_id"], user)


def check_user_update(db, item, data, user):
    check_user(db, data, user)
