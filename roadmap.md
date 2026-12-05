# Hospital Management System (HMS) — Roadmap

## 1. Project Overview
A role-based web application to automate core hospital workflows: doctor availability management, patient appointment booking, and medical history tracking.

**Goal:** Build a complete, working HMS from scratch using the mandatory tech stack, with clean RBAC, CRUD flows, search/dashboard insights, and basic REST APIs.

---

## 2. Mandatory Tech Stack (Compliance)
| Requirement | Implementation |
|---|---|
| Backend | Python + **Flask** |
| Templating / Frontend | **Jinja2**, **HTML**, **CSS**, **Bootstrap** (minimal/optional JS only) |
| Database | **SQLite** via **Flask-SQLAlchemy**, created **programmatically** (no manual DB setup) |
| Auth | Secure registration/login, **session management**, **password hashing** |
| Architecture | Role-Based Access Control (RBAC) + CRUD + Search + Dashboards + REST APIs (JSON) |

**Constraints to follow**
- No manual external DB creation; `db.create_all()` (and seed) runs from app code.
- Use Bootstrap for UI; keep client-side JS minimal (only for charts/UX if needed).
- No secrets hardcoded in commits; use config/env where appropriate.

---

## 3. Roles & Access (RBAC)
| Role | Access |
|---|---|
| **Admin (pre-existing superuser)** | Seeded on first run. Manages doctors/patients, departments, views all appointments, platform stats. |
| **Doctor** | Manages profile & availability, views assigned appointments, updates appointment status, adds treatment/medical notes. |
| **Patient** | Self-registers, searches doctors, books/cancels appointments, views own appointments & medical history. |

**Access rules**
- Unauthenticated: landing/login/register only.
- Route protection via login-required decorators and role checks.
- Users can only access/modify their own records (except Admin).

---

## 4. Core Features (Scope)
### 4.1 Authentication
- Patient registration; Doctor accounts created by Admin (or approved flow).
- Login/logout, session-based auth, hashed passwords (Werkzeug).
- Pre-existing Admin seeded programmatically.

### 4.2 Core CRUD
- **Admin:** CRUD doctors, departments/specializations; view/manage users & appointments.
- **Doctor:** CRUD availability slots; update appointment status; create/update treatment records (medical history).
- **Patient:** book/cancel/reschedule (as allowed) appointments; update profile.

### 4.3 Search & Dashboards
- Search doctors by name/specialization/department/availability.
- Admin search/filter users and appointments.
- Dashboards with summary cards and charts (Chart.js/Matplotlib or Bootstrap+minimal JS) for stats like total doctors/patients, appointments by status/date.

### 4.4 REST API (JSON)
Basic endpoints to demonstrate backend data handling (session/token-simple as project-appropriate):
- `GET /api/health`
- `GET /api/doctors` (list/search)
- `GET /api/doctors/<id>`
- `GET /api/appointments` (role-filtered)
- `GET /api/appointments/<id>`
- `POST /api/appointments` (book)
- `PATCH/PUT /api/appointments/<id>` (status/update)
- `GET /api/patients/<id>/history` (authorized)

*(Finalize exact shapes during Step 7; keep consistent JSON responses.)*

---

## 5. Proposed Data Model (SQLite / SQLAlchemy)
- **User**: `id`, `name`, `email` (unique), `password_hash`, `role` (`admin|doctor|patient`), `phone`, `created_at`, `is_active`.
- **Department/Specialization**: `id`, `name`, `description`.
- **DoctorProfile**: `id`, `user_id` (FK), `department_id` (FK), `qualification`, `experience_years`, `bio`.
- **PatientProfile**: `id`, `user_id` (FK), `dob`, `gender`, `blood_group`, `address`.
- **Availability**: `id`, `doctor_id` (FK), `date`, `start_time`, `end_time`, `is_booked`/`status`.
- **Appointment**: `id`, `patient_id` (FK), `doctor_id` (FK), `availability_id` (FK, optional), `date`, `time`, `status` (`booked|completed|cancelled`), `reason`, `created_at`.
- **Treatment/MedicalRecord**: `id`, `appointment_id` (FK), `patient_id` (FK), `doctor_id` (FK), `diagnosis`, `prescription`, `notes`, `created_at`.

> Final fields may be refined during implementation; relationships and constraints enforced via SQLAlchemy.

---

## 6. Suggested Project Structure
```text
hospital_management/
├── app/
│   ├── __init__.py          # app factory, extensions, DB init/seed
│   ├── config.py            # config (SQLite URI, secret key)
│   ├── extensions.py        # db, (login/session helpers)
│   ├── models.py            # SQLAlchemy models
│   ├── seed.py              # programmatic admin/seed data
│   ├── auth/                # auth routes
│   ├── admin/               # admin routes
│   ├── doctor/              # doctor routes
│   ├── patient/             # patient routes
│   ├── api/                 # JSON API blueprints
│   ├── templates/           # Jinja2 templates (base + role pages)
│   └── static/              # css, images, minimal js
├── instance/                # sqlite db (auto-created)
├── requirements.txt
├── run.py                   # entry point
└── roadmap.md
```

---

## 7. 7-Step Execution Plan

### Step 1 — Project Foundation & Setup (**Today**)
**Objective:** Create a runnable Flask skeleton with DB wiring and base UI.
- [ ] Initialize project structure (`app/`, blueprints/packages, `templates/`, `static/`, `instance/`).
- [ ] Add `requirements.txt` (Flask, Flask-SQLAlchemy, etc.).
- [ ] Implement app factory + config (`SQLite` URI, secret key) in code.
- [ ] Initialize SQLAlchemy and **programmatic DB creation** (`db.create_all()` on startup).
- [ ] Create base Jinja2 layout with Bootstrap (navbar, flash messages, container).
- [ ] Add landing/home page and placeholder routes.
- [ ] Add `run.py` and verify app runs locally.

**Deliverable:** App starts, renders base page, and auto-creates the SQLite DB file.  
**Done when:** `python run.py` works and home page loads with no manual DB steps.

---

### Step 2 — Authentication & RBAC Core
**Objective:** Secure access with role-based sessions.
- [ ] Define `User` (and role) model with password hashing.
- [ ] Implement patient registration, login, logout.
- [ ] Add session management and auth decorators (`login_required`, role guards).
- [ ] Seed pre-existing **Admin** account programmatically.
- [ ] Protect routes and add role-based redirects.

**Deliverable:** Admin/Doctor/Patient can log in to role-appropriate areas.  
**Done when:** Unauthorized access is blocked and admin exists after fresh DB init.

---

### Step 3 — Admin Module (Management CRUD)
**Objective:** Admin can manage platform master data and users.
- [ ] Admin dashboard (key counts).
- [ ] CRUD Departments/Specializations.
- [ ] CRUD Doctors (creates linked doctor user/profile).
- [ ] View/search/manage Patients.
- [ ] View all appointments with filters (status/date/doctor).

**Deliverable:** Fully working admin management screens.  
**Done when:** Admin can create/edit/delete/list core records via UI.

---

### Step 4 — Doctor Module (Availability & Appointments)
**Objective:** Doctors manage schedules and patient visits.
- [ ] Doctor dashboard (today/upcoming appointments).
- [ ] Doctor profile view/edit.
- [ ] CRUD availability slots (date/time).
- [ ] View assigned appointments; update status (completed/cancelled).
- [ ] Add diagnosis/prescription/notes for an appointment (medical record).

**Deliverable:** Doctor workflow end-to-end.  
**Done when:** Doctor can set availability and complete an appointment with notes.

---

### Step 5 — Patient Module (Booking & History)
**Objective:** Patients can find doctors and manage care.
- [ ] Patient dashboard (upcoming/past appointments).
- [ ] Profile view/edit.
- [ ] Search doctors by name/specialization/availability.
- [ ] Book appointment against available slot; prevent double-booking.
- [ ] Cancel appointment; view medical history/treatment records.

**Deliverable:** Patient booking and history flow end-to-end.  
**Done when:** Patient can book, see, cancel appointments and view past records.

---

### Step 6 — Dashboards, Search & Charts
**Objective:** Visibility and usability improvements.
- [ ] Admin/Doctor/Patient summary dashboards with stat cards.
- [ ] Charts for key metrics (appointments by status/day, etc.).
- [ ] Unified search/filter UX across lists (doctors, appointments, users).
- [ ] Pagination/empty states and basic responsive polish.

**Deliverable:** Insightful dashboards and working search/filters.  
**Done when:** Stats reflect DB data and charts render correctly.

---

### Step 7 — REST APIs, Validation & Final Polish
**Objective:** Meet API requirement and harden the app.
- [ ] Implement JSON REST endpoints for core resources (doctors, appointments, history).
- [ ] Consistent API responses/errors (`{"status": ..., "data": ...}` / error codes).
- [ ] Input validation, flash messages, and safe error handling.
- [ ] Confirm programmatic DB seed/setup, clean config, and README/run steps.
- [ ] Manual smoke test of all role flows and CRUD paths.

**Deliverable:** Submission-ready HMS meeting all mandatory conditions.  
**Done when:** All required components (RBAC, auth, CRUD, search/dashboard, APIs) work on a fresh run.

---

## 8. Step 1 (Today) — Implementation Checklist
- [x] Create `roadmap.md` with full 7-step plan.
- [x] Scaffold Flask project structure.
- [x] Add dependencies and app config.
- [x] Wire SQLAlchemy + auto DB creation.
- [x] Build base Bootstrap layout + home page.
- [x] Run and verify the app.

---

## 9. Notes / Risks to Watch
- **Double-booking:** enforce at DB/app level when booking slots.
- **RBAC leaks:** every sensitive route must check role + ownership.
- **DB setup rule:** never require manual DB creation; always bootstrap in code.
- **JS scope:** keep minimal; prefer server-rendered Jinja2 flows.
- **Data integrity:** use FK relations and sensible status transitions for appointments.
