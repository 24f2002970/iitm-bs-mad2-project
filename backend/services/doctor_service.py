from application.models import Doctor,DoctorAvailability, db
from services.service_errors import ServiceError
from services.user_service import UserService

class DoctorService():
    @staticmethod
    def get_all():
        return Doctor.query.all()
    
    @staticmethod
    def get_by_id(id):
        doctor= Doctor.query.get(id)

        if not doctor:
            raise ServiceError("That id Doctor is not found!")
        return doctor 
    
    @staticmethod
    def get_top_6():
        doctors= Doctor.query.filter(Doctor.blacklist==False).order_by(Doctor.id.desc()).limit(6).all()
        return doctors
    
    @staticmethod
    def create(data):
        try:
            doctor= Doctor(**data)
            db.session.add(doctor)
            db.session.commit()
        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return doctor
    
    @staticmethod
    def delete(id):
        doctor= Doctor.query.get(id)

        if not doctor:
            raise ServiceError("That id Doctor is not found!")
        
        user= UserService.get_by_id(doctor.user_id)
        db.session.delete(doctor)
        db.session.delete(user)
        db.session.commit()
        return {"message":f"Doctor with id {id} is Successfully deleted!"},200
    
    @staticmethod
    def update(data):
        doctor= Doctor.query.get(data["id"])

        if not doctor:
            raise ServiceError("That id Doctor is not found!")

        try:
            
            for key in data:
                setattr(doctor, key, data[key])

            db.session.commit()
        
        except:
            ServiceError("Data attributes are not accordingly!")

        return doctor
    
