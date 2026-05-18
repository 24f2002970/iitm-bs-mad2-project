from application.models import Patient, db , Appointment,Treatment
from services.service_errors import ServiceError
from services.user_service import UserService

# best way is to take model= Patient

class PatientService():
    @staticmethod
    def get_all():
        return Patient.query.all()
    
    @staticmethod
    def get_by_id(id):
        patient= Patient.query.get(id)

        if not patient:
            raise ServiceError("That id Patient is not found!")
        
        return patient
    
    @staticmethod
    def get_top_6():
        patients= Patient.query.filter(Patient.blacklist==False).order_by(Patient.id.desc()).limit(6).all()
        return patients
    
    @staticmethod
    def create(data):
        try:
            patient= Patient(**data)
            db.session.add(patient)
            db.session.commit()

        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return patient
    
    @staticmethod
    def delete(id):
        patient= Patient.query.get(id)

        if not patient:
            raise ServiceError("That id Patient is not found!")
        
        user= UserService.get_by_id(patient.user_id)
        db.session.delete(patient)
        db.session.delete(user)
        db.session.commit()

        return {"message":"The patient is successfully deleted!"},200
    
    @staticmethod
    def update(data):
        
        patient= Patient.query.get(data['id'])

        if not patient:
            raise ServiceError("That id Patient is not found!") 
        
        try:
            for key in data:
                setattr(patient, key, data[key])

                db.session.commit()
        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return patient
    

    @staticmethod
    def getPatientDoctHist(patient_id, doctor_id):

        try:
            appointments= Appointment.query.filter_by(patient_id= patient_id, doctor_id= doctor_id, status="checked").all()
        except:
            raise ServiceError("Not able to fetch Appoitments for a patient and doctor history!")
        return appointments
            
        

