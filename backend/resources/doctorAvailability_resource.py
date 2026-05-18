from flask import jsonify, request
from flask_restful import marshal
# from flask_restful import Resource
from flask_restx import Resource
from datetime import datetime, timedelta
from application.models import DoctorAvailability,db
from services import DoctorAvailabilityService
from resources.marshal_fields import doctor_availability_fields
from resources.auth_resource import jwt_required, role_required


# /api/availability/<int:doctor_id> -> for getting a doctor availability for next 7 days
class DoctorAvailabilityResource(Resource):
  @jwt_required()
  def get(self, doctor_id):

    today= datetime.today()
    next_7_days= [(today+ timedelta(days=i)).date() for i in range(7)]

    
    next_7_ava= []
    for date in next_7_days:
      ava= DoctorAvailabilityService.availability({"doct_id":doctor_id, "date":date})

      if ava:
        next_7_ava.append(marshal(ava, doctor_availability_fields))

    return jsonify(next_7_ava=next_7_ava)
  

  @role_required("doctor")
  def patch(self, doctor_id):
    args= request.get_json()

    for ava in args:
      avail= DoctorAvailability.query.filter_by(date=ava,doct_id= doctor_id).one_or_none()
  

      if avail:
        avail.first_shift= args[ava][0]
        avail.sec_shift= args[ava][1]

        db.session.commit()

    return {"message":"Availability of the doctor is successfully added!"}
  

class DoctorAvailabilityByIdResouce(Resource):
  @jwt_required()
  def patch(self, id):
    data= request.get_json()

    data["id"]=id 
    item= DoctorAvailabilityService.update(data)

    if item:
      return jsonify(message="Successfully updated")
    else:
      return jsonify(message="Unable to update doctor availability"), 404
    
     
