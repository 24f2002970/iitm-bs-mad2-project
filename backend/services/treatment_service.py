from application.models import Treatment, db
from services.service_errors import ServiceError
from datetime import datetime

Model= Treatment


class TreatmentService():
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
            if "visit_date" in data:
                data["visit_date"] = datetime.strptime(data["visit_date"], "%Y-%m-%d").date()
            if "visit_time" in data:
                data["visit_time"]= datetime.strptime(data["visit_time"], "%H:%M:%S").time()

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
            if "visit_date" in data:
                data["visit_date"] = datetime.strptime(data["visit_date"], "%Y-%m-%d").date()
            if "visit_time" in data:
                data["visit_time"]= datetime.strptime(data["visit_time"], "%H:%M:%S").time()



            for key in data:
                setattr(item, key, data[key])

            db.session.commit()

        except:
            raise ServiceError("Data attributes are not accordingly!")
        
        return item