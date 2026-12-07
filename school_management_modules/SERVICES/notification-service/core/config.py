import os
from pathlib import Path

from dotenv import load_dotenv

# One .env file in the project root is shared by every service
load_dotenv(Path(__file__).resolve().parents[3] / ".env")

SERVICE_NAME = "notification"

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "Vishva@123")
DB_NAME = os.getenv("NOTIFICATION_DB_NAME", "school_notifications_db")

SECRET_KEY = os.getenv("SECRET_KEY", "")
if len(SECRET_KEY) < 32:
    raise RuntimeError("Set SECRET_KEY (at least 32 characters) in the .env file")

ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = int(os.getenv("ACCESS_TOKEN_MINUTES", "30"))
REFRESH_TOKEN_DAYS = int(os.getenv("REFRESH_TOKEN_DAYS", "7"))

AUTH_URL = os.getenv("AUTH_URL", "http://127.0.0.1:8001")
STUDENT_URL = os.getenv("STUDENT_URL", "http://127.0.0.1:8002")
TEACHER_URL = os.getenv("TEACHER_URL", "http://127.0.0.1:8003")
COURSE_URL = os.getenv("COURSE_URL", "http://127.0.0.1:8004")
