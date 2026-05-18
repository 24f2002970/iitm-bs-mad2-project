from application.models import Appointment, db
from datetime import datetime
from services.service_errors import ServiceError

class AppointmentService():
    @staticmethod
    def get_all():
        return Appointment.query.all()
    
    @staticmethod
    def get_by_id(id):
        appointment= Appointment.query.get(id)

        if not appointment:
            raise ServiceError("That id Appointment is not found!")
        
        return appointment
    
    @staticmethod
    def get_top_6():
        appointments= Appointment.query.order_by(Appointment.appointment_date.desc()).limit(6).all()
        return appointments
    
    @staticmethod
    def create(data):
        try:
            data['appointment_date']= datetime.strptime(data['appointment_date'], "%Y-%m-%d").date()
            data['appointment_s_time']= datetime.strptime(data['appointment_s_time'], "%H:%M").time()
            data['appointment_e_time']= datetime.strptime(data['appointment_e_time'], "%H:%M").time()
            appointment= Appointment(**data)
            print(appointment)
            db.session.add(appointment)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            print(f"Error: {e}")
            raise ServiceError(f"Data attributes are not accordingly! \n {e}" )

        return appointment
    
    @staticmethod
    def delete(id):
        appointment= Appointment.query.get(id)

        if not appointment:
            raise ServiceError("That id Appointment is not found!")
        
        db.session.delete(appointment)
        db.session.commit()

        return {"message":"The apppointment is successfully deleted!"},200
    
    @staticmethod
    def update(data):
        appointment= Appointment.query.get(data['id'])

        if not appointment:
            raise ServiceError("That id Appointment is not found!")
        
        try:
            for key in data:
                setattr(appointment, key, data[key])

            db.session.commit()
        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return appointment


             

        
    
