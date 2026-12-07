"""Run once to create the first admin:  python create_admin.py"""
from getpass import getpass

from sqlalchemy import select

from core.database import SessionLocal
from core.security import hash_password
from models import Role, User

ROLES = ["admin", "teacher", "student", "parent", "accountant"]

with SessionLocal() as db:
    for name in ROLES:
        if not db.scalar(select(Role).where(Role.name == name)):
            db.add(Role(name=name))
    db.commit()

    username = input("Admin username: ").strip()
    email = input("Admin email: ").strip()
    password = getpass("Password (8 or more characters, hidden while typing): ")
    if len(username) < 3 or "@" not in email or not 8 <= len(password.encode()) <= 72:
        raise SystemExit("Check the username, email and password length")
    if db.scalar(select(User).where((User.username == username) | (User.email == email))):
        raise SystemExit("That username or email already exists")

    role = db.scalar(select(Role).where(Role.name == "admin"))
    db.add(User(username=username, email=email, password_hash=hash_password(password), role_id=role.id))
    db.commit()
    print("Admin created")
