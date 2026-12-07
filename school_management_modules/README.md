# Green Globe International School - Microservices

| Service | Port | Main URLs |
|---|---|---|
| gateway | 8000 | forwards /<service>/... |
| auth | 8001 | /login, /refresh, /logout, /users, /roles |
| student | 8002 | /students, /guardians, /enrollments |
| teacher | 8003 | /teachers, /teacher-qualifications |
| course | 8004 | /classes, /subjects, /class-subjects, /timetables |
| attendance | 8005 | /student-attendance, /teacher-attendance, /leave-requests |
| exam | 8006 | /exams, /exam-schedules, /marks, /grade-scales, /results |
| fees | 8007 | /fee-structures, /student-fees, /payments |
| notification | 8008 | /notification-templates, /notifications, /notification-recipients |

## Run (Windows, from this folder)

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env

Edit `.env`: set DB_PASSWORD, SECRET_KEY and check the schema names.

    cd services\auth-service
    python create_admin.py
    cd ..\..
    python run_all.py

Open http://127.0.0.1:8001/docs, click **Authorize**, and log in with your admin.
Each service has its own /docs page. Authorize works on all of them.

Through the gateway the same URL has the service name first:
http://127.0.0.1:8000/student/students

## Tables

The code expects the columns in `tables_reference.sql`. If your table has a
different column name or type, change your table or the file in `models/`.

## Not included

- Sending real email or SMS (they stay "pending")
- Parent access to a child's records (guardians are not linked to a login)
- File upload for photos (photo_url stores a link)
- Any teacher can mark attendance and marks for any class
