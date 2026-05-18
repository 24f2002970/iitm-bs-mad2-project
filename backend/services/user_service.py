from application.models import User,Patient, Doctor, db 
from services.service_errors import ServiceError


class UserService():
    @staticmethod
    def get_all():
        return User.query.all()
    
    @staticmethod
    def get_by_id(id):
        user= User.query.get(id)

        if not user:
            raise ServiceError("That id user is not found!")
         ## it will show that service error and that message
        return user
    
    @staticmethod
    def create(data):
        try:
            user= User(**data)
            db.session.add(user)
            db.session.commit()
        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return user
    
    @staticmethod
    def delete(id):
        user= User.query.get(id)

        if not user:
            raise ServiceError("That id user is not found!")

        db.session.delete(user)
        db.session.commit()
        return {"message":"user with {id} is deleted successfully!"},200
    
    @staticmethod
    def update(data):
        
        user= User.query.get(data['id'])

        if not user:
            raise ServiceError("That id user is not found!")


        try:
            for key in data:
                setattr(user,key, data[key])

            db.session.commit()

        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return user
    
    @staticmethod
    def get_id(user_id):
        try:
            user= User.query.get(user_id)

            if user and (user.role=="doctor"):
                doctor= Doctor.query.filter_by(user_id=user_id).one_or_none()
                return doctor
            elif user and user.role=="patient":
                patient= Patient.query.filter_by(user_id=user_id).one_or_none()
                return patient
            else:
                return {"message":"Unable to fetch this user!"},404
        except:
            raise ServiceError("Data attributes are not accordingly!")

                
        
        
        
