from flask import request, jsonify
from datetime import datetime
from application.models import db
from flask_restful import reqparse, marshal, marshal_with
# from flask_restful import Resource
from flask_restx import Resource
from services import DoctorService, UserService, PatientService
from resources.marshal_fields import doctor_fields, doctor_with_appointments_fields
from resources.auth_resource import role_required, current_user, jwt_required
from werkzeug.security import generate_password_hash
from application.caching import cache

parser= reqparse.RequestParser()

parser.add_argument("username", type=str, required=True)
parser.add_argument("password", type= str, required=True)
parser.add_argument("email", type=str, required=True)
parser.add_argument("name", type=str, required=True)
parser.add_argument("experience", type=str,required=True )
parser.add_argument("specialization", type=str )
parser.add_argument("about", type=str )
parser.add_argument("dept_id", type=int, required=True)
parser.add_argument("rating", type=int,required=True )
parser.add_argument("photo_path", type=str)
parser.add_argument("blacklist", type=bool)



# /api/docotor/<id> -> for get particular id doctor and delete and update(put)(mean completly replace each attribute ) , patch -> means replace some decided attributes

# @cache.memoize(timeout=60)
# def get_doct(id):
#   doctor= DoctorService.get_by_id(id)

#   if not doctor:
#     return None 
  
#   return marshal(doctor, doctor_with_appointments_fields)
  

class DoctorResource(Resource):
  @jwt_required()
  def get(self, id):
    doctor= DoctorService.get_by_id(id)

    if not doctor:
      return {"message": "Wrong credentials"}, 401
    
    return marshal(doctor, doctor_with_appointments_fields)
    
    
  

  @role_required("admin")
  @marshal_with(doctor_with_appointments_fields)
  def put(self, id):
    doctor= DoctorService.get_by_id(id)

    if not doctor:
      return jsonify(message="Doctor not found!"),404
    
    try:
      doctor= DoctorService.get_by_id(id)
      args= parser.parse_args()

      user_args= {
        "id":doctor.user_id,
        "username":args['username'],
        "email":args["email"],
        "password":generate_password_hash(args['password']),
        "role":"doctor"
      }

      updated_user= UserService.update(user_args)

      doctor_args={
        'id': id,
        "user_id":doctor.user_id,
        "name":args['name'],
        "experience": args['experience'],
        "specialization": args['specialization'],
        "about": args['about'],
        "dept_id": args['dept_id'],
        "rating": args['rating'],
        "photo_path": args['photo_path'],
        "blacklist": args['blacklist'],
      }

      updated_doctor= DoctorService.update(doctor_args)
    except:
      db.session.rollback()

      return {"message":"Data attributes are not accordingly!"},400

    return updated_doctor
  
  

  @role_required("admin")
  @marshal_with(doctor_with_appointments_fields)
  def patch(self, id):
    doctor= DoctorService.get_by_id(id)

    if not doctor:
      return jsonify(message="Doctor not found!"),404
    
    args= request.get_json()

    args['id']= id
    updated_doctor= DoctorService.update(args)

    return updated_doctor



  @role_required("admin")
  def delete(self, id):
    del_message= DoctorService.delete(id)

    return del_message




# /api/doctor -> for get and post (creating)
class DoctorListResource(Resource):
  @role_required("admin")
  @marshal_with(doctor_fields)
  def get(self):
    top_6_doctors= DoctorService.get_top_6()
    return top_6_doctors
  

  @role_required("admin")
  def post(self):

    try:
      user=None
      args= parser.parse_args()

      user_args= {
        "username":args['username'],
        "email":args["email"],
        "password":generate_password_hash(args['password']),
        "role":"doctor"
      }

      user= UserService.create(user_args)

      doctor_args={
        "user_id":user.id,
        "name":args['name'],
        "experience": args['experience'],
        "specialization": args['specialization'],
        "about": args['about'],
        "dept_id": args['dept_id'],
        "rating": args['rating'],
        "photo_path": args['photo_path'],
        "blacklist": args['blacklist'],
      }

      doctor= DoctorService.create(doctor_args)
    except:
      if user:
        db.session.delete(user)
        db.session.commit()

      db.session.rollback()

      return {"message":"Data attributes are not accordingly!"},400
    
  

    return marshal(doctor, doctor_fields)


class DoctorCompleteListResource(Resource):
  @role_required("admin")
  def get(self):
    doctors= DoctorService.get_all()
    return marshal(doctors, doctor_fields)




@role_required('admin')
def addDoctorBlacklist(id):
  updated_doctor= DoctorService.update({"id":id, "blacklist":True})

  if updated_doctor:
    return jsonify(message="The doctor is Successfully added in blacklist!!")
  else:
    return jsonify(message="Unable to add this doctor in blacklist!!"),404



