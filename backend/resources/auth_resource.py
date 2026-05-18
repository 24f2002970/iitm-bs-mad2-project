from functools import wraps
from flask import Blueprint, request, jsonify
from application.models import User, db 
from flask_jwt_extended import current_user, jwt_required, create_access_token
from services import UserService, PatientService
from werkzeug.security import generate_password_hash, check_password_hash

def role_required(required_role):
    def wrapper(fn):
        @wraps(fn)
        @jwt_required()
        def decorator(*args, **kwargs):
            if current_user.role != required_role:
                return jsonify("unauthorized"), 403
            return fn(*args, **kwargs)
        return decorator
    return wrapper



auth_bp= Blueprint('auth', __name__, url_prefix="/api/auth")



@auth_bp.route("/login", methods=['POST'])
def login():
  username= request.json.get("username", None)
  password= request.json.get("password", None)

  user= User.query.filter_by(username= username).one_or_none()
  print(user)

  if not (user and check_password_hash(user.password, password)):
    return jsonify(message="Wrong credentials!"),400
  
  access_toke= create_access_token(identity=user)

  return jsonify(access_token= access_toke, user={
     'id':user.id,
     "username":user.username,
     "email":user.email,
     "role":user.role
  })

@auth_bp.route("/register", methods=["POST"])
def register_patient():
  username= request.json.get("username", None)
  email= request.json.get("email", None)
  password= request.json.get("password", None)
  role= "patient"

  user= User.query.filter_by(username= username).one_or_none()

  if user:
    return jsonify(message="This Username is already exist, try to user some other username!"), 403
  
  hashed_password= generate_password_hash(password)
  
  new_user= {
    "username":username,
    "email": email,
    "password": hashed_password,
    "role": role
    }
  
  
  created_user= UserService.create(new_user)
  created_patient= PatientService.create({"user_id":created_user.id})

  access_token= create_access_token(identity=created_user)

  return jsonify(access_token=access_token)
  


@role_required("admin")
@auth_bp.route("/dashboard")
def dashboard():
   return "hello"
  



  
