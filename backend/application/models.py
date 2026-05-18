from .database import db
from sqlalchemy import event
from sqlalchemy.engine import Engine
from datetime import datetime, timezone







@event.listens_for(Engine, 'connect')
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor= dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()



class BaseModel(db.Model):
    __abstract__=True
    id= db.Column(db.Integer, primary_key=True)
    created_at= db.Column(db.DateTime(timezone=True), default= lambda: datetime.now(timezone.utc))
    updated_at= db.Column(db.DateTime(timezone=True), default= lambda:datetime.now(timezone.utc), onupdate= lambda:datetime.now(timezone.utc))


class User(BaseModel):
    __tablename__= 'users'
    username= db.Column(db.String(80), unique=True, nullable=False)
    password= db.Column(db.String(200), nullable= False)
    email= db.Column(db.Text, nullable=False)
    role= db.Column(db.String(20), nullable= False) # admin, doctor, patient

    doctor= db.relationship('Doctor', back_populates='user',cascade="all, delete-orphan")
    patient= db.relationship('Patient', back_populates='user', cascade= "all, delete-orphan")



class Doctor(BaseModel):
    __tablename__= 'doctors'
    user_id= db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable= False)
    name= db.Column(db.String(20), nullable= False)
    experience= db.Column(db.Integer, nullable=False)
    specialization= db.Column(db.String(100))
    about= db.Column(db.String(50))
    dept_id= db.Column(db.Integer, db.ForeignKey('specializations.id', ondelete='CASCADE'), nullable=False)
    rating= db.Column(db.Float, nullable=False)
    photo_path= db.Column(db.String(200))
    blacklist= db.Column(db.Boolean,nullable=False, default=False)


    appointments= db.relationship('Appointment', back_populates='doctor', cascade='all, delete-orphan', order_by="desc(Appointment.id)")
    department= db.relationship("Department", back_populates="doctors")
    user= db.relationship("User", back_populates="doctor")
    availabilities= db.relationship("DoctorAvailability", back_populates='doctor', cascade='all, delete-orphan')


class Patient(BaseModel):
    __tablename__= 'patients'
    user_id= db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable= False)
    name= db.Column(db.String(20))
    age= db.Column(db.Integer)
    blacklist= db.Column(db.Boolean,nullable=False, default=False)

    appointments= db.relationship('Appointment', back_populates='patient', cascade= 'all, delete-orphan', order_by="desc(Appointment.id)")
    user= db.relationship("User", back_populates="patient")




class Appointment(BaseModel):
    __tablename__='appointments'
    patient_id= db.Column(db.Integer,db.ForeignKey('patients.id', ondelete='CASCADE'), nullable= False)
    doctor_id= db.Column(db.Integer,db.ForeignKey('doctors.id', ondelete='CASCADE'), nullable= False)
    appointment_date = db.Column(db.Date, nullable= False)
    appointment_s_time= db.Column(db.Time, nullable= False)
    appointment_e_time= db.Column(db.Time, nullable= False)
    patient_message= db.Column(db.String)
    status = db.Column(db.Enum("checked","unchecked",'cancel'), nullable= False, default="unchecked")
    doctor_avail_id= db.Column(db.Integer, db.ForeignKey("doctorAvailabilities.id", ondelete='CASCADE'), nullable=False)
    doctor_shift= db.Column(db.Enum("first_shift", "sec_shift"), nullable=False)

    doctor= db.relationship("Doctor", back_populates="appointments")
    patient= db.relationship("Patient", back_populates="appointments")
    treatments= db.relationship("Treatment", back_populates="appointment", cascade='all, delete-orphan')
    doctor_availability= db.relationship("DoctorAvailability", back_populates="appointment", single_parent=True)


class Treatment(BaseModel):
    __tablename__= 'treatments'
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id', ondelete='CASCADE'), nullable=False)
    visit_type= db.Column(db.String(), nullable=False)
    visit_date= db.Column(db.Date, nullable=False)
    visit_time= db.Column(db.Time, nullable=False, default= lambda: datetime.utcnow().time())
    test_done= db.Column(db.String(), nullable=False)
    diagnosis= db.Column(db.String(), nullable=False)
    prescription= db.Column(db.String(), nullable= False)
    status= db.Column(db.Boolean, nullable=False)
    med_101= db.Column(db.String())
    med_011= db.Column(db.String())
    med_100= db.Column(db.String())
    med_001= db.Column(db.String())

    appointment= db.relationship("Appointment", back_populates='treatments')


class Department(BaseModel):
    __tablename__='specializations'
    dept_name= db.Column(db.String(), nullable= False, unique=True)
    description= db.Column(db.String())

    doctors= db.relationship('Doctor', back_populates='department',cascade="all, delete-orphan", lazy=True)

class DoctorAvailability(BaseModel):
    __tablename__="doctorAvailabilities"
    doct_id= db.Column(db.Integer, db.ForeignKey('doctors.id', ondelete='CASCADE'), nullable=False)
    date= db.Column(db.Date, nullable=False)
    first_shift= db.Column(db.Enum("notDecided","available","notAvailable","booked", "pending"), nullable=False, default="notDecided") # 0 not given anything , 1 means available, -1 means not available
    sec_shift= db.Column(db.Enum("notDecided","available","notAvailable","booked", "pending"), nullable=False, default="notDecided")  # lly

    doctor= db.relationship("Doctor", back_populates='availabilities')
    appointment= db.relationship("Appointment", back_populates="doctor_availability", cascade="all, delete-orphan", uselist=False)

