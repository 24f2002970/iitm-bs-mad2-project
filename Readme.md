# 🏥 Hospital Management System

<div align="center">

![Project Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js-3-4FC08D?style=for-the-badge&logo=vue.js&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0+-000000?style=for-the-badge&logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**A comprehensive, role-based hospital management platform built with Flask and Vue.js**

[Features](#-features) • [Tech Stack](#-tech-stack) • [Installation](#-installation) • [API Documentation](#-api-documentation) • [Demo Video](#-demo-video)

</div>

---

## Table of Contents

- [About](#-about)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [System Architecture](#-system-architecture)
- [Database Schema](#-database-schema)
- [Installation](#-installation)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Usage Guide](#-usage-guide)
- [Background Tasks](#-background-tasks)
- [Performance Optimization](#-performance-optimization)
- [Demo Video](#-demo-video)
- [Author](#-author)
- [Contributing](#-contributing)
- [License](#-license)

---

## About

The **Hospital Management System** is a full-stack web application designed to streamline healthcare operations through role-based access control. It enables efficient management of doctors, patients, appointments, and medical treatments while providing automated reminders and comprehensive reporting capabilities.

### Academic Project

- **Course**: Bachelor's in Data Science
- **Institution**: IIT Madras
- **Student**: Aditya Kumar (24F2002970)
- **Open Source Contributions**: GSSoC'25 (Wardha Metro Station, CareSync)

---

## Features

### Admin Dashboard
- ✅ Complete CRUD operations for doctors and patients
- ✅ Appointment management and monitoring
- ✅ Patient history tracking
- ✅ Blacklist management for users
- ✅ Advanced search functionality
- ✅ Data analytics with Chart.js visualizations
- ✅ System-wide oversight and reporting

### Doctor Portal
- Diagnose and manage appointments
-  Set 7-day availability schedules
-  Access patient diagnosis history
-  Search assigned patients
-  View upcoming appointments
-  Cancel/reschedule appointments
-  Monthly HTML report via email

###  Patient Portal
-  Search departments and doctors
-  View doctor availability in real-time
-  Book appointments with custom notes
-  Access complete appointment history
-  View treatment records
-  Download treatment history as CSV
- Personal health analytics dashboard

###  Automated Features
- Daily appointment reminders via Google Chat Webhooks
- Monthly doctor reports sent via email
-  CSV export for patient treatment history
-  Background task processing with Celery
-  Redis-based caching for performance optimization

---

## Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| ![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white) | Web application framework |
| ![Flask-RESTful](https://img.shields.io/badge/Flask--RESTful-009688?style=flat) | RESTful API development |
| ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat) | ORM for database operations |
| ![JWT](https://img.shields.io/badge/JWT-000000?style=flat&logo=json-web-tokens&logoColor=white) | Secure authentication |
| ![Celery](https://img.shields.io/badge/Celery-37814A?style=flat&logo=celery&logoColor=white) | Background task processing |
| ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat&logo=redis&logoColor=white) | Message broker & caching |

### Frontend
| Technology | Purpose |
|------------|---------|
| ![Vue.js](https://img.shields.io/badge/Vue.js-4FC08D?style=flat&logo=vue.js&logoColor=white) | Progressive JavaScript framework |
| ![Pinia](https://img.shields.io/badge/Pinia-FFD859?style=flat) | State management |
| ![Bootstrap](https://img.shields.io/badge/Bootstrap_5-7952B3?style=flat&logo=bootstrap&logoColor=white) | Responsive UI design |
| ![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=flat&logo=chart.js&logoColor=white) | Data visualization |
| ![Axios](https://img.shields.io/badge/Axios-5A29E4?style=flat&logo=axios&logoColor=white) | HTTP client |

### Database & Tools
| Technology | Purpose |
|------------|---------|
| ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white) | Lightweight database |
| ![MailHog](https://img.shields.io/badge/MailHog-0078D4?style=flat) | Email testing |
| ![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=flat) | Email templating |
| ![Werkzeug](https://img.shields.io/badge/Werkzeug-000000?style=flat) | Password hashing |

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Admin UI   │  │  Doctor UI   │  │  Patient UI  │      │
│  │   (Vue 3)    │  │   (Vue 3)    │  │   (Vue 3)    │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘              │
│                            │                                 │
└────────────────────────────┼─────────────────────────────────┘
                             │
                    ┌────────▼────────┐
                    │   API Gateway   │
                    │  (Flask Routes) │
                    └────────┬────────┘
                             │
┌────────────────────────────┼─────────────────────────────────┐
│                   APPLICATION LAYER                           │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐         │
│  │ Flask-RESTful│ │   JWT Auth   │ │  SQLAlchemy  │         │
│  │   Endpoints  │ │   Middleware │ │     ORM      │         │
│  └──────┬───────┘ └──────┬───────┘ └──────┬───────┘         │
│         │                 │                 │                 │
│         └─────────────────┴─────────────────┘                 │
│                           │                                   │
└───────────────────────────┼───────────────────────────────────┘
                            │
┌───────────────────────────┼───────────────────────────────────┐
│                    BACKGROUND TASKS                            │
│  ┌────────────────────────┴────────────────────────┐          │
│  │              Celery Worker                       │          │
│  │  ┌─────────────┐  ┌──────────────┐             │          │
│  │  │ Daily Email │  │ CSV Export   │             │          │
│  │  │  Reminders  │  │  Generation  │             │          │
│  │  └─────────────┘  └──────────────┘             │          │
│  └────────────────────┬────────────────────────────┘          │
│                       │                                       │
│           ┌───────────▼────────────┐                         │
│           │   Redis Message Broker  │                         │
│           └────────────────────────┘                         │
└───────────────────────────────────────────────────────────────┘
                            │
┌───────────────────────────┼───────────────────────────────────┐
│                      DATA LAYER                                │
│           ┌───────────────▼────────────┐                      │
│           │      SQLite Database        │                      │
│           │  ┌──────────────────────┐  │                      │
│           │  │  Users, Doctors,     │  │                      │
│           │  │  Patients, Appts,    │  │                      │
│           │  │  Treatments, Avail.  │  │                      │
│           │  └──────────────────────┘  │                      │
│           └────────────────────────────┘                      │
└───────────────────────────────────────────────────────────────┘
```

---

## Database Schema

### Entity Relationship Diagram

```
┌──────────────┐
│     User     │
│──────────────│
│ id (PK)      │
│ username     │
│ email        │
│ password     │
│ role         │
│ is_active    │
└──────┬───────┘
       │
       │ 1:1
       │
   ┌───┴────┬──────────────────┐
   │        │                  │
   ▼        ▼                  ▼
┌─────────┐ ┌──────────┐  ┌─────────┐
│ Patient │ │  Doctor  │  │  Admin  │
│─────────│ │──────────│  │─────────│
│ id (PK) │ │ id (PK)  │  │ id (PK) │
│ user_id │ │ user_id  │  │ user_id │
│ name    │ │ name     │  │ name    │
│ phone   │ │ specialty│  │ ...     │
│ dob     │ │ dept_id  │  └─────────┘
└────┬────┘ └────┬─────┘
     │           │
     │ 1:N       │ 1:N
     │           │
     │    ┌──────▼──────────┐
     │    │   Department    │
     │    │─────────────────│
     │    │ id (PK)         │
     │    │ name            │
     │    │ description     │
     │    └─────────────────┘
     │           │
     │           │ 1:N
     │           │
     │    ┌──────▼──────────┐
     │    │Doctor_Availability│
     │    │─────────────────│
     │    │ id (PK)         │
     │    │ doctor_id (FK)  │
     │    │ date            │
     │    │ start_time      │
     │    │ end_time        │
     │    │ is_booked       │
     │    └─────┬───────────┘
     │          │
     │          │ 1:N
     │          │
     └──────────┴─────┐
                │     │
                ▼     ▼
         ┌──────────────────┐
         │   Appointment    │
         │──────────────────│
         │ id (PK)          │
         │ patient_id (FK)  │
         │ doctor_id (FK)   │
         │ availability_id  │
         │ date_time        │
         │ status           │
         │ notes            │
         └────────┬─────────┘
                  │
                  │ 1:N
                  │
            ┌─────▼──────┐
            │ Treatment  │
            │────────────│
            │ id (PK)    │
            │ appt_id    │
            │ diagnosis  │
            │ prescription│
            │ date       │
            └────────────┘
```

### Key Relationships

| Relationship Type | Description |
|-------------------|-------------|
| **One-to-One** | User ↔ Patient, User ↔ Doctor |
| **One-to-Many** | Department → Doctor, Doctor → Appointment, Patient → Appointment, Appointment → Treatment, Doctor → Doctor_Availability, Doctor_Availability → Appointment |

---

##  Installation

### Prerequisites

- Python 3.8+
- Node.js 14+ and npm
- Redis Server
- MailHog (for email testing)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system
```

### Step 2: Backend Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python seeds.py  # This will create dummy data
```

### Step 3: Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Build for production
npm run build
```

### Step 4: Start Redis Server

```bash
# On Windows (if installed via chocolatey):
redis-server

# On macOS (via Homebrew):
brew services start redis

# On Linux:
sudo service redis-server start
```

### Step 5: Start MailHog (Email Testing)

```bash
# Download and run MailHog
# Visit: https://github.com/mailhog/MailHog/releases
# Run the executable or:
mailhog
```

### Step 6: Start Celery Worker

```bash
# In a new terminal, activate venv and run:
celery -A app.celery worker --loglevel=info

# For periodic tasks (beat):
celery -A app.celery beat --loglevel=info
```

### Step 7: Run the Application

```bash
# Start Flask server
python app.py

# Application will be available at:
# http://localhost:5000
```

---

## 📚 API Documentation

### Authentication Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/register` | Register new user | ❌ |
| POST | `/api/login` | User login | ❌ |
| POST | `/api/logout` | User logout | ✅ |

### Admin Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/admin/doctors` | Get all doctors | ✅ Admin |
| POST | `/api/admin/doctors` | Add new doctor | ✅ Admin |
| PUT | `/api/admin/doctors/<id>` | Update doctor info | ✅ Admin |
| DELETE | `/api/admin/doctors/<id>` | Delete doctor | ✅ Admin |
| GET | `/api/admin/patients` | Get all patients | ✅ Admin |
| POST | `/api/admin/blacklist/<id>` | Add to blacklist | ✅ Admin |
| GET | `/api/admin/appointments` | Get all appointments | ✅ Admin |

### Doctor Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/doctor/appointments` | Get upcoming appointments | ✅ Doctor |
| POST | `/api/doctor/availability` | Set 7-day availability | ✅ Doctor |
| GET | `/api/doctor/availability` | Get availability | ✅ Doctor |
| POST | `/api/doctor/diagnose/<appt_id>` | Diagnose appointment | ✅ Doctor |
| GET | `/api/doctor/patients` | Get assigned patients | ✅ Doctor |
| GET | `/api/doctor/patient-history/<id>` | Get patient diagnosis history | ✅ Doctor |

### Patient Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/patient/departments` | Search departments | ✅ Patient |
| GET | `/api/patient/doctors` | Search doctors | ✅ Patient |
| POST | `/api/patient/appointment` | Book appointment | ✅ Patient |
| GET | `/api/patient/appointments` | Get my appointments | ✅ Patient |
| GET | `/api/patient/treatments` | Get treatment history | ✅ Patient |
| GET | `/api/patient/treatments/export` | Export treatments as CSV | ✅ Patient |

###  Complete API Documentation

**[View Full API Specification (YAML)](https://drive.google.com/file/d/1bVxhBKTbJzSaLBg2xlEZAttJILLBuR8Q/view?usp=sharing)**

---

## Project Structure

```
hospital-management-system/
│
├── 📂 backend/
│   ├── 📂 app/
│   │   ├── __init__.py
│   │   ├── models.py          # Database models
│   │   ├── routes/
│   │   │   ├── admin.py       # Admin endpoints
│   │   │   ├── doctor.py      # Doctor endpoints
│   │   │   └── patient.py     # Patient endpoints
│   │   ├── auth.py            # JWT authentication
│   │   └── tasks.py           # Celery tasks
│   ├── config.py              # Configuration
│   ├── seeds.py               # Database seeding
│   └── requirements.txt       # Python dependencies
│
├── 📂 frontend/
│   ├── 📂 src/
│   │   ├── 📂 components/
│   │   │   ├── AdminDashboard.vue
│   │   │   ├── DoctorDashboard.vue
│   │   │   └── PatientDashboard.vue
│   │   ├── 📂 stores/         # Pinia stores
│   │   ├── 📂 router/         # Vue Router
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json           # Node dependencies
│   └── vue.config.js
│
├── 📂 templates/
│   └── email_template.html    # Jinja2 email template
│
├── 📂 static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── app.py                     # Main Flask application
├── celery_config.py           # Celery configuration
├── README.md
└── .gitignore
```

---

## Usage Guide

### Default Login Credentials

After running `seeds.py`, use these credentials:

```
Admin:
- Email: admin@hospital.com
- Password: admin123

Doctor:
- Email: doctor1@hospital.com
- Password: doctor123

Patient:
- Email: patient1@hospital.com
- Password: patient123
```

### Admin Workflow

1. **Login** to admin dashboard
2. **Add Doctors**: Navigate to "Manage Doctors" → "Add New Doctor"
3. **Monitor Appointments**: View all appointments in the system
4. **Manage Users**: Search, edit, or blacklist users
5. **View Analytics**: Check system statistics and charts

### Doctor Workflow

1. **Login** to doctor portal
2. **Set Availability**: Navigate to "My Availability" → Set next 7 days
3. **View Appointments**: Check upcoming appointments
4. **Diagnose Patients**: Click on appointment → Enter diagnosis and prescription
5. **Patient History**: View complete diagnosis history per patient

### Patient Workflow

1. **Login** to patient portal
2. **Search Doctors**: Browse by department or search by name
3. **Check Availability**: View doctor's available time slots
4. **Book Appointment**: Select time slot → Add notes → Confirm
5. **View History**: Check past appointments and treatments
6. **Export Data**: Download treatment history as CSV

---

## Background Tasks

### Celery Tasks Configuration

The application uses **Celery** for asynchronous task processing:

#### 1. Daily Reminder Emails
```python
@celery.task
def send_daily_reminders():
    """Send appointment reminders via Google Chat Webhooks"""
    # Executes every day at 8:00 AM
    # Sends reminders for appointments scheduled for today
```

#### 2. Monthly Doctor Reports
```python
@celery.task
def generate_monthly_report(doctor_id):
    """Generate HTML report and email to doctor"""
    # Executes on 1st of every month
    # Includes: total appointments, patients seen, revenue
```

#### 3. CSV Export Generation
```python
@celery.task
def generate_patient_csv(patient_id):
    """Generate treatment history CSV"""
    # On-demand task triggered by patient
    # Exports: date, doctor, diagnosis, prescription
```

### Celery Beat Schedule

```python
from celery.schedules import crontab

celery.conf.beat_schedule = {
    'send-daily-reminders': {
        'task': 'tasks.send_daily_reminders',
        'schedule': crontab(hour=8, minute=0),
    },
    'monthly-doctor-reports': {
        'task': 'tasks.generate_monthly_report',
        'schedule': crontab(day_of_month=1, hour=9, minute=0),
    },
}
```

---

## ⚡ Performance Optimization

### Caching Strategy

The application implements **Redis caching** for frequently accessed data:

```python
# Cache doctor availability (expires in 1 hour)
@cache.cached(timeout=3600, key_prefix='doctor_availability')
def get_doctor_availability(doctor_id):
    return DoctorAvailability.query.filter_by(doctor_id=doctor_id).all()

# Cache department list (expires in 24 hours)
@cache.cached(timeout=86400, key_prefix='departments')
def get_all_departments():
    return Department.query.all()
```

### Optimized Queries

- **Eager Loading**: Using SQLAlchemy's `joinedload` to reduce N+1 queries
- **Indexing**: Database indexes on frequently queried fields
- **Pagination**: Implementing cursor-based pagination for large datasets

---

## Demo Video

 **[Watch Project Demo](https://youtu.be/your-video-link)** *(Coming Soon)*

---

## Author

**Aditya Kumar**

-  Bachelor's in Data Science
-  IIT Madras
-  Email: 24f2002970@ds.study.iitm.ac.in
-  Roll No: 24F2002970
-  Open Source Contributor: GSSoC'25
  - **Projects**: Wardha Metro Station, CareSync
  - **Focus**: Web Development, Data Science, ML Modeling

### About Me

I'm passionate about building analytical solutions and machine learning models. Currently pursuing my Bachelor's in Data Science, I'm actively involved in open-source contributions through programs like GSSoC'25 and aspiring to participate in GSoC. My expertise spans data analysis, ML modeling, and full-stack web development.

---

##  Contributing

Contributions, issues, and feature requests are welcome!

1. **Fork** the repository
2. **Create** your feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use Vue 3 Composition API for new components
- Write meaningful commit messages
- Add unit tests for new features
- Update documentation as needed

---

##  License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

##  Acknowledgments

- **IIT Madras** for academic support
- **GSSoC'25** for open-source learning opportunities
- **Flask & Vue.js** communities for excellent documentation
- **ChatGPT** for dummy data generation assistance (2% design & JS)

---

##  Known Issues & Future Enhancements

### Known Issues
- Email sending requires MailHog for local testing
- Google Chat webhooks need proper configuration

### Planned Features
-  Mobile application (React Native)
-  Real-time notifications using WebSockets
-  Advanced analytics dashboard
-  Payment gateway integration
-  Google Calendar integration
-  Two-factor authentication
-  Multi-language support
-  SMS notifications for appointments

---

##  Support

If you encounter any issues or have questions:

- Email: 24f2002970@ds.study.iitm.ac.in
-  Issues: [Create an issue](https://github.com/yourusername/hospital-management-system/issues)

---

<div align="center">

###  Star this repository if you found it helpful!

**Made with  by Aditya Kumar**

![Built with Love](https://img.shields.io/badge/Built%20with-❤️-red?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js-4FC08D?style=for-the-badge&logo=vue.js&logoColor=white)

</div>