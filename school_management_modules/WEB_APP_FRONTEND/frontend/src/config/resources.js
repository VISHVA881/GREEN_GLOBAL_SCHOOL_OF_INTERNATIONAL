// One entry per table. To add or change a column on screen, edit it here.
const ADMIN = ["admin"];
const ALL = ["admin", "teacher", "student", "parent", "accountant"];
const STAFF = ["admin", "teacher", "accountant"];
const TEACHING = ["admin", "teacher"];
const FEES = ["admin", "accountant"];

// field(name, label, type, extra settings)
const f = (name, label, type = "text", extra = {}) => ({ name, label, type, ...extra });
const req = { required: true };
const choice = (name, label, options, extra = {}) => f(name, label, "select", { options, ...extra });
const ref = (name, label, source, extra = {}) => f(name, label, "ref", { source, ...extra });

// How a record from another table is shown in drop-down lists.
// "roles" limits who may load the list (no roles = everyone).
export const SOURCES = {
  users: { roles: ADMIN, path: "/auth/users", label: (r) => `${r.username} (${r.email})` },
  roles: { roles: ADMIN, path: "/auth/roles", label: (r) => r.name },
  students: { roles: STAFF, path: "/student/students", label: (r) => `${r.first_name} ${r.last_name} (${r.admission_no})` },
  teachers: { roles: STAFF, path: "/teacher/teachers", label: (r) => `${r.first_name} ${r.last_name} (${r.employee_no})` },
  classes: { path: "/course/classes", label: (r) => `${r.class_name}-${r.section} (${r.academic_year})` },
  subjects: { path: "/course/subjects", label: (r) => `${r.subject_name} (${r.subject_code})` },
  classSubjects: {
    path: "/course/class-subjects",
    uses: ["classes", "subjects"],
    label: (r, name) => `${name("classes", r.class_id)}: ${name("subjects", r.subject_id)}`,
  },
  exams: { path: "/exam/exams", label: (r) => `${r.exam_name} (${r.academic_year})` },
  schedules: {
    path: "/exam/exam-schedules",
    uses: ["exams", "classes", "subjects"],
    label: (r, name) =>
      `${name("exams", r.exam_id)}, ${name("classes", r.class_id)}, ${name("subjects", r.subject_id)}`,
  },
  feeStructures: { roles: FEES,
    path: "/fees/fee-structures",
    uses: ["classes"],
    label: (r, name) => `${r.fee_type} ₹${r.amount}, ${name("classes", r.class_id)}`,
  },
  studentFees: { roles: FEES,
    path: "/fees/student-fees",
    uses: ["students"],
    label: (r, name) => `#${r.id} ${name("students", r.student_id)}, due ${r.due_date} (${r.status})`,
  },
  templates: { roles: ADMIN, path: "/notification/notification-templates", label: (r) => r.name },
};

const GENDER = ["male", "female", "other"];
const ATTENDANCE = ["present", "absent", "late", "leave"];
const year = f("academic_year", "Academic year", "text", { ...req, placeholder: "2026-27", pattern: "\\d{4}-\\d{2}" });

export const RESOURCES = [
  {
    key: "users", group: "Administration", title: "Users", path: "/auth/users",
    read: ADMIN, write: ADMIN,
    fields: [
      f("username", "Username", "text", req),
      f("email", "Email", "email", req),
      f("phone", "Phone"),
      f("password", "Password", "password", { required: true, hideInTable: true, help: "8 or more characters" }),
      ref("role_id", "Role", "roles", req),
      f("is_active", "Active", "checkbox", { editOnly: true }),
    ],
  },
  {
    key: "students", group: "Students", title: "Students", path: "/student/students",
    read: STAFF, write: ADMIN,
    fields: [
      f("admission_no", "Admission no", "text", req),
      f("first_name", "First name", "text", req),
      f("last_name", "Last name", "text", req),
      f("date_of_birth", "Date of birth", "date", req),
      choice("gender", "Gender", GENDER, req),
      f("admission_date", "Admission date", "date", req),
      choice("status", "Status", ["active", "inactive", "transferred", "passed_out"]),
      f("phone", "Phone"),
      f("email", "Email", "email", { hideInTable: true }),
      f("blood_group", "Blood group", "text", { hideInTable: true }),
      f("address", "Address", "text", { hideInTable: true }),
      f("city", "City", "text", { hideInTable: true }),
      f("pincode", "Pincode", "text", { hideInTable: true }),
      f("photo_url", "Photo link", "text", { hideInTable: true }),
      ref("user_id", "Login account", "users", { hideInTable: true }),
    ],
  },
  {
    key: "guardians", group: "Students", title: "Guardians", path: "/student/guardians",
    read: STAFF, write: ADMIN,
    fields: [
      ref("student_id", "Student", "students", { required: true, fixed: true }),
      f("name", "Name", "text", req),
      f("relationship", "Relationship", "text", req),
      f("phone", "Phone", "text", req),
      f("email", "Email", "email"),
      f("occupation", "Occupation"),
      f("address", "Address", "text", { hideInTable: true }),
      f("is_primary", "Primary contact", "checkbox"),
    ],
  },
  {
    key: "enrollments", group: "Students", title: "Enrollments", path: "/student/enrollments",
    read: STAFF, write: ADMIN,
    fields: [
      ref("student_id", "Student", "students", { required: true, fixed: true }),
      ref("class_id", "Class", "classes", req),
      year,
      f("roll_no", "Roll no", "number"),
      choice("status", "Status", ["active", "completed", "withdrawn"]),
    ],
  },
  {
    key: "teachers", group: "Teachers", title: "Teachers", path: "/teacher/teachers",
    read: STAFF, write: ADMIN,
    fields: [
      f("employee_no", "Employee no", "text", req),
      f("first_name", "First name", "text", req),
      f("last_name", "Last name", "text", req),
      f("email", "Email", "email", req),
      f("phone", "Phone", "text", req),
      f("joining_date", "Joining date", "date", req),
      f("specialization", "Specialization"),
      f("experience_years", "Experience (years)", "number"),
      choice("status", "Status", ["active", "inactive", "resigned"]),
      f("date_of_birth", "Date of birth", "date", { hideInTable: true }),
      choice("gender", "Gender", GENDER, { hideInTable: true }),
      f("address", "Address", "text", { hideInTable: true }),
      f("photo_url", "Photo link", "text", { hideInTable: true }),
      ref("user_id", "Login account", "users", { hideInTable: true }),
    ],
  },
  {
    key: "qualifications", group: "Teachers", title: "Qualifications", path: "/teacher/teacher-qualifications",
    read: TEACHING, write: ADMIN,
    fields: [
      ref("teacher_id", "Teacher", "teachers", { required: true, fixed: true }),
      f("degree", "Degree", "text", req),
      f("institution", "Institution"),
      f("passing_year", "Passing year", "number"),
      f("percentage", "Percentage", "decimal"),
    ],
  },
  {
    key: "classes", group: "Courses", title: "Classes", path: "/course/classes",
    read: ALL, write: ADMIN,
    fields: [
      f("class_name", "Class", "text", req),
      f("section", "Section", "text", req),
      year,
      ref("class_teacher_id", "Class teacher", "teachers"),
      f("room_no", "Room no"),
      f("capacity", "Capacity", "number"),
    ],
  },
  {
    key: "subjects", group: "Courses", title: "Subjects", path: "/course/subjects",
    read: ALL, write: ADMIN,
    fields: [
      f("subject_code", "Code", "text", req),
      f("subject_name", "Name", "text", req),
      choice("subject_type", "Type", ["theory", "practical", "activity"]),
      f("description", "Description", "textarea"),
    ],
  },
  {
    key: "class-subjects", group: "Courses", title: "Class subjects", path: "/course/class-subjects",
    read: ALL, write: ADMIN,
    fields: [
      ref("class_id", "Class", "classes", req),
      ref("subject_id", "Subject", "subjects", req),
      ref("teacher_id", "Teacher", "teachers"),
      f("periods_per_week", "Periods per week", "number"),
    ],
  },
  {
    key: "timetables", group: "Courses", title: "Timetable", path: "/course/timetables",
    read: ALL, write: ADMIN,
    fields: [
      ref("class_subject_id", "Class and subject", "classSubjects", req),
      choice("day_of_week", "Day", ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday"], req),
      f("period_no", "Period", "number", req),
      f("start_time", "Start", "time", req),
      f("end_time", "End", "time", req),
    ],
  },
  {
    key: "student-attendance", group: "Attendance", title: "Student records", path: "/attendance/student-attendance",
    read: TEACHING, write: TEACHING,
    fields: [
      ref("student_id", "Student", "students", { required: true, fixed: true }),
      ref("class_id", "Class", "classes", { required: true, fixed: true }),
      f("attendance_date", "Date", "date", { required: true, fixed: true }),
      choice("status", "Status", ATTENDANCE, req),
      ref("marked_by", "Marked by", "teachers", { required: true, fixed: true, formRoles: ADMIN }),
      f("remarks", "Remarks"),
    ],
  },
  {
    key: "teacher-attendance", group: "Attendance", title: "Teacher records", path: "/attendance/teacher-attendance",
    read: ADMIN, write: ADMIN,
    fields: [
      ref("teacher_id", "Teacher", "teachers", { required: true, fixed: true }),
      f("attendance_date", "Date", "date", { required: true, fixed: true }),
      choice("status", "Status", ATTENDANCE, req),
      f("check_in", "Check in", "time"),
      f("check_out", "Check out", "time"),
      f("remarks", "Remarks"),
    ],
  },
  {
    key: "exams", group: "Examinations", title: "Exams", path: "/exam/exams",
    read: ALL, write: ADMIN,
    fields: [
      f("exam_name", "Exam name", "text", req),
      f("exam_type", "Type", "text", { required: true, placeholder: "quarterly" }),
      year,
      f("start_date", "Start date", "date"),
      f("end_date", "End date", "date"),
      choice("status", "Status", ["scheduled", "ongoing", "completed", "published"], {
        help: "Students see results only when published",
      }),
    ],
  },
  {
    key: "exam-schedules", group: "Examinations", title: "Exam schedule", path: "/exam/exam-schedules",
    read: ALL, write: ADMIN,
    fields: [
      ref("exam_id", "Exam", "exams", { required: true, fixed: true }),
      ref("class_id", "Class", "classes", req),
      ref("subject_id", "Subject", "subjects", req),
      f("exam_date", "Date", "date", req),
      f("start_time", "Start", "time"),
      f("end_time", "End", "time"),
      f("max_marks", "Max marks", "decimal", req),
      f("pass_marks", "Pass marks", "decimal", req),
    ],
  },
  {
    key: "marks", group: "Examinations", title: "Marks", path: "/exam/marks",
    read: TEACHING, write: TEACHING,
    fields: [
      ref("exam_schedule_id", "Exam paper", "schedules", { required: true, fixed: true }),
      ref("student_id", "Student", "students", { required: true, fixed: true }),
      f("marks_obtained", "Marks", "decimal", { help: "Leave empty if absent" }),
      f("is_absent", "Absent", "checkbox"),
      ref("entered_by", "Entered by", "teachers", { required: true, fixed: true, formRoles: ADMIN }),
      f("remarks", "Remarks"),
    ],
  },
  {
    key: "grade-scales", group: "Examinations", title: "Grade scales", path: "/exam/grade-scales",
    read: ALL, write: ADMIN,
    fields: [
      f("grade", "Grade", "text", req),
      f("min_percentage", "Min %", "decimal", req),
      f("max_percentage", "Max %", "decimal", req),
      f("grade_point", "Grade point", "decimal"),
      f("remarks", "Remarks"),
    ],
  },
  {
    key: "fee-structures", group: "Fees", title: "Fee structures", path: "/fees/fee-structures",
    read: FEES, write: FEES,
    fields: [
      ref("class_id", "Class", "classes", req),
      year,
      f("fee_type", "Fee type", "text", { required: true, placeholder: "tuition" }),
      f("amount", "Amount (₹)", "decimal", req),
      choice("frequency", "Frequency", ["monthly", "quarterly", "yearly", "one_time"], req),
    ],
  },
  {
    key: "student-fees", group: "Fees", title: "Student fees", path: "/fees/student-fees",
    read: FEES, write: FEES,
    fields: [
      ref("student_id", "Student", "students", { required: true, fixed: true }),
      ref("fee_structure_id", "Fee", "feeStructures", { required: true, fixed: true }),
      f("amount_due", "Amount due (₹)", "decimal", { help: "Leave empty to use the fee structure amount" }),
      f("discount", "Discount (₹)", "decimal"),
      f("fine", "Fine (₹)", "decimal"),
      f("due_date", "Due date", "date", req),
      f("status", "Status", "text", { readOnly: true }),
    ],
    action: { label: "Mark overdue fees", path: "/fees/student-fees/mark-overdue" },
  },
  {
    key: "templates", group: "Notifications", title: "Templates", path: "/notification/notification-templates",
    read: ADMIN, write: ADMIN,
    fields: [
      f("name", "Name", "text", req),
      choice("channel", "Channel", ["email", "sms", "in_app"], req),
      f("subject", "Subject"),
      f("body", "Message", "textarea", req),
    ],
  },
];

export const canRead = (resource, role) => resource.read.includes(role);
export const canWrite = (resource, role) => resource.write.includes(role);

export const canSee = (source, role) => SOURCES[source].roles?.includes(role) ?? true;
