from flask import jsonify, request
from application.models import db
from flask_restful import marshal_with, marshal, reqparse
# from flask_restful import Resource
from flask_restx import Resource
from resources.marshal_fields import appointment_fields
from services import AppointmentService, DoctorService, PatientService
from resources.auth_resource import role_required, jwt_required, current_user


parser= reqparse.RequestParser()

parser.add_argument("patient_id",type=int, required=True)
parser.add_argument("doctor_id", type=int, required=True)
parser.add_argument("appointment_date", type=str,required=True)
parser.add_argument("appointment_s_time", type=str,required=True)
parser.add_argument("appointment_e_time", type=str,required=True)
parser.add_argument("patient_message", type=str)
parser.add_argument("status", type=str)
parser.add_argument("doctor_avail_id", type=int, required=True)
parser.add_argument("doctor_shift", type=str, required=True)





"""/api/appoint/<int:id> -> get, put, patch"""
class AppointmentResource(Resource):

  @jwt_required()
  def get(self, id):

    if current_user.role=='admin' or current_user.role=='doctor':

      appoint= AppointmentService.get_by_id(id)

      if not appoint:
        return jsonify(message="This id appointment is not found!"),404
      
      doctor= DoctorService.get_by_id(appoint.doctor_id)

      if current_user.role=='doctor' and doctor.user_id!= current_user.id:
        return jsonify(message="Can't access another's informations!"),404
      
      return marshal(appoint, appointment_fields)
    
    else:
      return jsonify(message="Unauthorized!"),404
    

  @jwt_required()
  def delete(self, id):
    appoint= AppointmentService.get_by_id(id)

    if not appoint:
      return jsonify(message="This id appointment is not found!"),404
    
    doctor= DoctorService.get_by_id(appoint.doctor_id)
    patient= PatientService.get_by_id(appoint.patient_id)

    if current_user.role=="patient" and patient.user_id!=current_user.id:
      return jsonify(message="Can't access another's informations!"),404
    elif current_user.role=="doctor" and doctor.user_id!=current_user.id:
      return jsonify(message="Can't access another's informations!"),404
    
    del_mess= AppointmentService.delete(id)
    
    return del_mess
  

  @jwt_required()
  def patch(self, id):
    appoint= AppointmentService.get_by_id(id)

    if not appoint:
      return jsonify(message="This id appointment is not found!"),404
    
    doctor= DoctorService.get_by_id(appoint.doctor_id)
    patient= PatientService.get_by_id(appoint.patient_id)

    if current_user.role=="patient" and patient.user_id!=current_user.id:
      return jsonify(message="Can't access another's informations!"),404
    elif current_user.role=="doctor" and doctor.user_id!=current_user.id:
      return jsonify(message="Can't access another's informations!"),404
    
    args= request.get_json()
    args['id']=id 

    updated_appoint= AppointmentService.update(args)
    
    return marshal(updated_appoint, appointment_fields)

  



"""/api/appoints -> get, post"""
class AppointmentListResource(Resource):
  @role_required("admin")
  @marshal_with(appointment_fields)
  def get(self):
    top_6_appoits= AppointmentService.get_top_6()
    return top_6_appoits
  

  @jwt_required()
  def post(self):
    if current_user.role=='patient':
      args= parser.parse_args()
      print(args)
      try:
        appoint= AppointmentService.create(args)
      except Exception as e:
        return {"message": str(e)}, 400

      return marshal(appoint, appointment_fields)

    else:
      return jsonify(message="Un-Authorized!"),404
    
class AppointmentCompleteListResouce(Resource):
  @role_required("admin")
  def get(self):
    appoints= AppointmentService.get_all()
    return marshal(appoints, appointment_fields)
    

@role_required('doctor')
def makeAppointChecked(id):
  appoint= AppointmentService.get_by_id(id)

  if not appoint:
    return jsonify(message="This id appointment is not found!"),404
  
  doctor= DoctorService.get_by_id(appoint.doctor_id)

  if current_user.role=="doctor" and doctor.user_id!=current_user.id:
    return jsonify(message="Can't access another's informations!"),404
  
  update_appoint= AppointmentService.update({'id':id, "status":"checked"})

  return jsonify(message="This Appointment is checked!")


@jwt_required()
def makeAppointCancel(id):
  appoint= AppointmentService.get_by_id(id)

  if not appoint:
    return jsonify(message="This id appointment is not found!"),404
  
  doctor= DoctorService.get_by_id(appoint.doctor_id)
  patient= PatientService.get_by_id(appoint.patient_id)

  if current_user.role=="patient" and patient.user_id!=current_user.id:
    return jsonify(message="Can't access another's informations!"),404
  elif current_user.role=="doctor" and doctor.user_id!=current_user.id:
    return jsonify(message="Can't access another's informations!"),404
  
  updated_appoint= AppointmentService.update({'id':id, "status":"cancel"})

  return jsonify(message=f"Successfully canceled!")

  



