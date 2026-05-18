from flask import jsonify, request
from application.models import db
from flask_restful import marshal, marshal_with, reqparse
# from flask_restful import Resource
from flask_restx import Resource
from services import PatientService, UserService
from resources.auth_resource import current_user, role_required, jwt_required
from resources.marshal_fields import patient_with_appointments_fields, appointment_fields, patient_fields
from werkzeug.security import generate_password_hash, check_password_hash

parser= reqparse.RequestParser()

parser.add_argument("username",type=str, required=True)
parser.add_argument("password",type=str, required=True)
parser.add_argument("email",type=str, required=True)
parser.add_argument("user_id", type=int, required=True)
parser.add_argument("name", type=str)
parser.add_argument("age", type=int)
parser.add_argument("blacklist", type=bool)


"""/api/patient/<int:id> -> for get , delete, put(replace whole attribute once at a time), patch(for replace or update some attributes) for a patient"""

class PatientResource(Resource):

  @jwt_required()
  def get(self, id):
    if current_user.role=='admin' or current_user.role=='patient':
      patient= PatientService.get_by_id(id)

      if not patient:
        return jsonify(message="Patient not found!"),404
      
      if current_user.role=="patient" and patient.user_id!= current_user.id:
        return jsonify(message="Can't access another user information!"), 404
      
      return marshal(patient, patient_with_appointments_fields)
    
    return jsonify(message="Not authorized!"), 404
  
  
  @jwt_required()
  def put(self, id):
    if current_user.role=='admin' or current_user.role=='patient':
      patient= PatientService.get_by_id(id)

      if not patient:
        return jsonify(message="Patient not found!"),404
      
      if current_user.role=="patient" and patient.user_id!= current_user.id:
        return jsonify(message="Can't access another user information!"), 404
      
      args= parser.parse_args()
      
      try:
        user= UserService.get_by_id(args["user_id"])

        if args["password"]==user.password:
          password= args["password"]

        else:
          password= generate_password_hash(args["password"])

        user_args= {
          "id":args['user_id'],
          "username":args["username"],
          "password": password,
          "email":args["email"]
        }
        updated_user= UserService.update(user_args)

        patient_args={
          "id":id,
          "name":args['name'],
          "age":args['age']
        }

        updated_patient= PatientService.update(patient_args)
      except:
        db.session.rollback()
        return jsonify(message="Data is unsufficent"),404

      return marshal(updated_patient, patient_with_appointments_fields)
    
    return jsonify(message="Not authorized!"), 404
  

  @jwt_required()
  def patch(self, id):
    if current_user.role=='admin' or current_user.role=='patient':
      patient= PatientService.get_by_id(id)

      if not patient:
        return jsonify(message="Patient not found!"),404
      
      if current_user.role=="patient" and patient.user_id!= current_user.id:
        return jsonify(message="Can't access another user information!"), 404
      
      args= request.get_json()
      
      args['id']= id
      updated_patient= PatientService.update(args)

      return marshal(updated_patient, patient_with_appointments_fields)
    
    return jsonify(message="Not authorized!"), 404


  @jwt_required()
  def delete(self, id):
    patient= PatientService.get_by_id(id)

    if not patient:
      return jsonify(message="Patient not found!"), 404
    
    del_message= PatientService.delete(id)

    return del_message
    



"""/api/patients_top6"""
class PatientListResources(Resource):
  # @marshal_with(marshal_fields) either decorator or return function
  @role_required("admin")
  def get(self):
    top_6_patients= PatientService.get_top_6()
    return marshal(top_6_patients, patient_with_appointments_fields)
  




"""/api/patients"""
class PatientsCompleteResource(Resource):
  @role_required("admin")
  def get(self):
    patients= PatientService.get_all()
    return marshal(patients, patient_fields)






@role_required('admin')
def addPatientBlacklist(id):
  updated_patient= PatientService.update({"id":id, "blacklist":True})

  return jsonify(message='Successfully added in blacklist!!')


@jwt_required()
def patientDoctorHist(patient_id, doctor_id):
  appoints= PatientService.getPatientDoctHist(patient_id,doctor_id )

  return marshal(appoints, appointment_fields)

