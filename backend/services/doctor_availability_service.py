from application.models import DoctorAvailability, db
from services.service_errors import ServiceError

Model= DoctorAvailability


class DoctorAvailabilityService():
    @staticmethod
    def get_all():
        return Model.query.all()
    
    @staticmethod
    def get_by_id(id):
        item= Model.query.get(id)

        if not item:
            raise ServiceError("Id item not found!")
        
        return item 
    
    @staticmethod
    def create(data):
        try:
            item= Model(**data)
            db.session.add(item)
            db.session.commit()
        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return item 
    
    @staticmethod
    def delete(id):
        item= Model.query.get(id)
        
        if not item:
            raise ServiceError("Id item not found!")
        
        db.session.delete(item)
        db.session.commit()

        return {"message":"The item is successfully deleted!"},200
    
    @staticmethod
    def update(data):
        item= Model.query.get(data['id'])

        if not item:
            raise ServiceError("Id item not found!")
        
        try:
            for key in data:
                setattr(item, key, data[key])

            db.session.commit()

        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return item
    
    @staticmethod
    def availability(data):
        try:
            ava= Model.query.filter_by(**data).one_or_none()

            if not ava and data['date']:
                ava= Model(**data)
                db.session.add(ava)
                db.session.commit()
            
            return ava
        except:
            raise ServiceError("Unable to fetch doctor availability!")