-- Green Globe International School : School Management System
-- MySQL 8.x : one database per microservice
-- "Ref" columns hold an ID from another service, so they have no FOREIGN KEY.

-- =====================================================
-- 1. AUTHENTICATION & AUTHORIZATION
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_auth_db;
USE school_auth_db;

CREATE TABLE IF NOT EXISTS roles (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(30)  NOT NULL UNIQUE,
    description     VARCHAR(200),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS users (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    username        VARCHAR(50)  NOT NULL UNIQUE,
    email           VARCHAR(100) NOT NULL UNIQUE,
    phone           VARCHAR(15),
    password_hash   VARCHAR(255) NOT NULL,
    role_id         INT NOT NULL,
    is_active       BOOLEAN NOT NULL DEFAULT TRUE,
    last_login      DATETIME,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

CREATE TABLE IF NOT EXISTS refresh_tokens (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT NOT NULL,
    token_hash      VARCHAR(255) NOT NULL UNIQUE,
    expires_at      DATETIME NOT NULL,
    is_revoked      BOOLEAN NOT NULL DEFAULT FALSE,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

INSERT IGNORE INTO roles (name) VALUES
    ('admin'), ('teacher'), ('student'), ('parent'), ('accountant');

-- =====================================================
-- 2. STUDENT MANAGEMENT
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_student_db;
USE school_student_db;

CREATE TABLE IF NOT EXISTS students (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT UNIQUE,                          -- Ref: school_auth_db.users
    admission_no    VARCHAR(20) NOT NULL UNIQUE,
    first_name      VARCHAR(50) NOT NULL,
    last_name       VARCHAR(50) NOT NULL,
    date_of_birth   DATE NOT NULL,
    gender          ENUM('male','female','other') NOT NULL,
    blood_group     VARCHAR(5),
    email           VARCHAR(100),
    phone           VARCHAR(15),
    address         VARCHAR(255),
    city            VARCHAR(50),
    pincode         VARCHAR(10),
    photo_url       VARCHAR(255),
    admission_date  DATE NOT NULL,
    status          ENUM('active','inactive','transferred','passed_out') NOT NULL DEFAULT 'active',
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS guardians (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    student_id      INT NOT NULL,
    name            VARCHAR(100) NOT NULL,
    relationship    VARCHAR(30) NOT NULL,
    phone           VARCHAR(15) NOT NULL,
    email           VARCHAR(100),
    occupation      VARCHAR(100),
    address         VARCHAR(255),
    is_primary      BOOLEAN NOT NULL DEFAULT FALSE,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS enrollments (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    student_id      INT NOT NULL,
    class_id        INT NOT NULL,                        -- Ref: school_course_db.classes
    academic_year   VARCHAR(9) NOT NULL,                 -- e.g. 2026-27
    roll_no         INT,
    status          ENUM('active','completed','withdrawn') NOT NULL DEFAULT 'active',
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (student_id, academic_year),
    UNIQUE (class_id, academic_year, roll_no),
    FOREIGN KEY (student_id) REFERENCES students(id)
);

-- =====================================================
-- 3. TEACHER MANAGEMENT
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_teacher_db;
USE school_teacher_db;

CREATE TABLE IF NOT EXISTS teachers (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    user_id          INT UNIQUE,                         -- Ref: school_auth_db.users
    employee_no      VARCHAR(20) NOT NULL UNIQUE,
    first_name       VARCHAR(50) NOT NULL,
    last_name        VARCHAR(50) NOT NULL,
    date_of_birth    DATE,
    gender           ENUM('male','female','other'),
    email            VARCHAR(100) NOT NULL UNIQUE,
    phone            VARCHAR(15) NOT NULL,
    address          VARCHAR(255),
    photo_url        VARCHAR(255),
    specialization   VARCHAR(100),
    experience_years INT NOT NULL DEFAULT 0,
    joining_date     DATE NOT NULL,
    status           ENUM('active','inactive','resigned') NOT NULL DEFAULT 'active',
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS teacher_qualifications (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id      INT NOT NULL,
    degree          VARCHAR(100) NOT NULL,
    institution     VARCHAR(150),
    passing_year    YEAR,
    percentage      DECIMAL(5,2),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE
);

-- =====================================================
-- 4. COURSE MANAGEMENT
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_course_db;
USE school_course_db;

CREATE TABLE IF NOT EXISTS classes (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    class_name       VARCHAR(20) NOT NULL,
    section          VARCHAR(5)  NOT NULL,
    academic_year    VARCHAR(9)  NOT NULL,
    class_teacher_id INT,                                -- Ref: school_teacher_db.teachers
    room_no          VARCHAR(10),
    capacity         INT NOT NULL DEFAULT 40,
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (class_name, section, academic_year)
);

CREATE TABLE IF NOT EXISTS subjects (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    subject_code    VARCHAR(20)  NOT NULL UNIQUE,
    subject_name    VARCHAR(100) NOT NULL,
    description     TEXT,
    subject_type    ENUM('theory','practical','activity') NOT NULL DEFAULT 'theory',
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS class_subjects (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    class_id         INT NOT NULL,
    subject_id       INT NOT NULL,
    teacher_id       INT,                                -- Ref: school_teacher_db.teachers
    periods_per_week INT,
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (class_id, subject_id),
    FOREIGN KEY (class_id)   REFERENCES classes(id),
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);

CREATE TABLE IF NOT EXISTS timetables (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    class_subject_id INT NOT NULL,
    day_of_week      ENUM('monday','tuesday','wednesday','thursday','friday','saturday') NOT NULL,
    period_no        INT NOT NULL,
    start_time       TIME NOT NULL,
    end_time         TIME NOT NULL,
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (class_subject_id, day_of_week, period_no),
    FOREIGN KEY (class_subject_id) REFERENCES class_subjects(id) ON DELETE CASCADE
);

-- =====================================================
-- 5. ATTENDANCE MANAGEMENT
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_attendance_db;
USE school_attendance_db;

CREATE TABLE IF NOT EXISTS student_attendance (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    student_id      INT NOT NULL,                        -- Ref: school_student_db.students
    class_id        INT NOT NULL,                        -- Ref: school_course_db.classes
    attendance_date DATE NOT NULL,
    status          ENUM('present','absent','late','leave') NOT NULL,
    marked_by       INT NOT NULL,                        -- Ref: school_teacher_db.teachers
    remarks         VARCHAR(255),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (student_id, attendance_date),
    INDEX (class_id, attendance_date)
);

CREATE TABLE IF NOT EXISTS teacher_attendance (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id      INT NOT NULL,                        -- Ref: school_teacher_db.teachers
    attendance_date DATE NOT NULL,
    status          ENUM('present','absent','late','leave') NOT NULL,
    check_in        TIME,
    check_out       TIME,
    remarks         VARCHAR(255),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (teacher_id, attendance_date)
);

CREATE TABLE IF NOT EXISTS leave_requests (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT NOT NULL,                        -- Ref: school_auth_db.users
    from_date       DATE NOT NULL,
    to_date         DATE NOT NULL,
    reason          VARCHAR(255) NOT NULL,
    status          ENUM('pending','approved','rejected') NOT NULL DEFAULT 'pending',
    approved_by     INT,                                 -- Ref: school_auth_db.users
    approved_at     DATETIME,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CHECK (to_date >= from_date)
);

-- =====================================================
-- 6. EXAMINATION & RESULTS
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_exam_db;
USE school_exam_db;

CREATE TABLE IF NOT EXISTS exams (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    exam_name       VARCHAR(100) NOT NULL,
    exam_type       VARCHAR(30)  NOT NULL,               -- unit_test, quarterly, annual
    academic_year   VARCHAR(9)   NOT NULL,
    start_date      DATE,
    end_date        DATE,
    status          ENUM('scheduled','ongoing','completed','published') NOT NULL DEFAULT 'scheduled',
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS exam_schedules (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    exam_id         INT NOT NULL,
    class_id        INT NOT NULL,                        -- Ref: school_course_db.classes
    subject_id      INT NOT NULL,                        -- Ref: school_course_db.subjects
    exam_date       DATE NOT NULL,
    start_time      TIME,
    end_time        TIME,
    max_marks       DECIMAL(5,2) NOT NULL,
    pass_marks      DECIMAL(5,2) NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (exam_id, class_id, subject_id),
    CHECK (pass_marks <= max_marks),
    FOREIGN KEY (exam_id) REFERENCES exams(id)
);

CREATE TABLE IF NOT EXISTS marks (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    exam_schedule_id INT NOT NULL,
    student_id       INT NOT NULL,                       -- Ref: school_student_db.students
    marks_obtained   DECIMAL(5,2),
    is_absent        BOOLEAN NOT NULL DEFAULT FALSE,
    remarks          VARCHAR(255),
    entered_by       INT NOT NULL,                       -- Ref: school_teacher_db.teachers
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (exam_schedule_id, student_id),
    CHECK (marks_obtained >= 0),
    FOREIGN KEY (exam_schedule_id) REFERENCES exam_schedules(id)
);

CREATE TABLE IF NOT EXISTS grade_scales (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    grade           VARCHAR(5) NOT NULL UNIQUE,
    min_percentage  DECIMAL(5,2) NOT NULL,
    max_percentage  DECIMAL(5,2) NOT NULL,
    grade_point     DECIMAL(4,2),
    remarks         VARCHAR(100),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CHECK (min_percentage <= max_percentage)
);

-- =====================================================
-- 7. FEES MANAGEMENT
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_fees_db;
USE school_fees_db;

CREATE TABLE IF NOT EXISTS fee_structures (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    class_id        INT NOT NULL,                        -- Ref: school_course_db.classes
    academic_year   VARCHAR(9)  NOT NULL,
    fee_type        VARCHAR(50) NOT NULL,                -- tuition, transport, exam
    amount          DECIMAL(10,2) NOT NULL,
    frequency       ENUM('monthly','quarterly','yearly','one_time') NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (class_id, academic_year, fee_type)
);

CREATE TABLE IF NOT EXISTS student_fees (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    student_id       INT NOT NULL,                       -- Ref: school_student_db.students
    fee_structure_id INT NOT NULL,
    amount_due       DECIMAL(10,2) NOT NULL,
    discount         DECIMAL(10,2) NOT NULL DEFAULT 0,
    fine             DECIMAL(10,2) NOT NULL DEFAULT 0,
    due_date         DATE NOT NULL,
    status           ENUM('pending','partial','paid','overdue') NOT NULL DEFAULT 'pending',
    created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (student_id, fee_structure_id, due_date),
    FOREIGN KEY (fee_structure_id) REFERENCES fee_structures(id)
);

CREATE TABLE IF NOT EXISTS payments (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    student_fee_id  INT NOT NULL,
    receipt_no      VARCHAR(30) NOT NULL UNIQUE,
    amount_paid     DECIMAL(10,2) NOT NULL,
    payment_date    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payment_mode    ENUM('cash','card','upi','bank_transfer','cheque') NOT NULL,
    transaction_ref VARCHAR(100),
    status          ENUM('success','pending','failed','refunded') NOT NULL DEFAULT 'success',
    received_by     INT,                                 -- Ref: school_auth_db.users
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CHECK (amount_paid > 0),
    FOREIGN KEY (student_fee_id) REFERENCES student_fees(id)
);

-- =====================================================
-- 8. NOTIFICATIONS
-- =====================================================
CREATE DATABASE IF NOT EXISTS school_notification_db;
USE school_notification_db;

CREATE TABLE IF NOT EXISTS notification_templates (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(100) NOT NULL UNIQUE,
    channel         ENUM('email','sms','in_app') NOT NULL,
    subject         VARCHAR(200),
    body            TEXT NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS notifications (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    template_id     INT,
    title           VARCHAR(200) NOT NULL,
    message         TEXT NOT NULL,
    channel         ENUM('email','sms','in_app') NOT NULL,
    created_by      INT NOT NULL,                        -- Ref: school_auth_db.users
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (template_id) REFERENCES notification_templates(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS notification_recipients (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    notification_id INT NOT NULL,
    user_id         INT NOT NULL,                        -- Ref: school_auth_db.users
    delivery_status ENUM('pending','sent','failed') NOT NULL DEFAULT 'pending',
    sent_at         DATETIME,
    read_at         DATETIME,
    error_message   VARCHAR(255),
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE (notification_id, user_id),
    FOREIGN KEY (notification_id) REFERENCES notifications(id) ON DELETE CASCADE
);
