from application.models import (
    db, User, Patient, Doctor,
    Appointment, Treatment,
    DoctorAvailability, Department
)
from app import app
from datetime import date, time, timedelta
import random
from werkzeug.security import generate_password_hash

with app.app_context():
    db.drop_all()
    db.create_all()

    print("🌱 Seeding database...")

    # =========================
    # 1️⃣ ADMIN
    # =========================
    admin = User(
        username="admin",
        email="admin@hospital.com",
        password=generate_password_hash("admin123"),
        role="admin"
    )
    db.session.add(admin)

    # =========================
    # 2️⃣ DEPARTMENTS
    # =========================
    departments = [
        Department(dept_name="Cardiology", description="Heart"),
        Department(dept_name="Neurology", description="Brain"),
        Department(dept_name="Orthopedics", description="Bones"),
        Department(dept_name="Dermatology", description="Skin"),
    ]

    db.session.add_all(departments)
    db.session.commit()

    # =========================
    # 3️⃣ DOCTORS
    # =========================
    doctors = []

    for i in range(1, 11):
        user = User(
            username=f"doctor{i}",
            email=f"doctor{i}@hospital.com",
            password=generate_password_hash("doctor123"),
            role="doctor"
        )
        db.session.add(user)
        db.session.flush()

        doctor = Doctor(
            user_id=user.id,
            name=f"Doctor {i}",
            experience=random.randint(1, 20),
            specialization=random.choice(
                ["Cardiologist", "Neurologist", "Orthopedic", "Dermatologist"]
            ),
            about="Experienced specialist",
            dept_id=random.choice(departments).id,
            rating=round(random.uniform(3.5, 5.0), 1),
            photo_path=f"/images/doctor{i}.jpg",
            blacklist=False
        )

        db.session.add(doctor)
        doctors.append(doctor)

    db.session.commit()

    # =========================
    # 4️⃣ PATIENTS
    # =========================
    patients = []

    for i in range(1, 11):
        user = User(
            username=f"patient{i}",
            email=f"patient{i}@mail.com",
            password=generate_password_hash("patient123"),
            role="patient"
        )
        db.session.add(user)
        db.session.flush()

        patient = Patient(
            user_id=user.id,
            name=f"Patient {i}",
            age=random.randint(18, 70),
            blacklist=False
        )

        db.session.add(patient)
        patients.append(patient)

    db.session.commit()

    # =========================
    # 5️⃣ DOCTOR AVAILABILITIES
    # =========================
    availabilities = []

    for i in range(10):
        availability = DoctorAvailability(
            doct_id=doctors[i].id,
            date=date.today() + timedelta(days=i),
            first_shift="available",
            sec_shift="available"
        )

        db.session.add(availability)
        availabilities.append(availability)

    db.session.commit()

    # =========================
    # 6️⃣ APPOINTMENTS (STRICT 1-1)
    # =========================
    appointments = []

    for i in range(10):
        appointment = Appointment(
            patient_id=patients[i].id,
            doctor_id=doctors[i].id,
            appointment_date=availabilities[i].date,
            appointment_s_time=time(10, 0),
            appointment_e_time=time(10, 30),
            patient_message="Need consultation",
            status=random.choice(["checked", "unchecked", "cancel"]),
            doctor_avail_id=availabilities[i].id,   # 🔥 unique usage
            doctor_shift=random.choice(["first_shift", "sec_shift"])
        )

        db.session.add(appointment)
        appointments.append(appointment)

    db.session.commit()

    # =========================
    # 7️⃣ TREATMENTS
    # =========================
    for appt in appointments:
        treatment = Treatment(
            appointment_id=appt.id,
            visit_type="OPD",
            visit_date=appt.appointment_date,
            visit_time=time(10, 15),
            test_done="Blood Test",
            diagnosis="Mild condition",
            prescription="Paracetamol",
            status=True,
            med_101="Morning",
            med_011="Afternoon",
            med_100="Evening",
            med_001="Night"
        )
        db.session.add(treatment)

    db.session.commit()

    print("✅ Database seeded successfully!")
