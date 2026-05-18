from flask import jsonify
# from flask_restful import Resource
from flask_restx import Resource
from services import UserService
from resources.auth_resource import jwt_required

class UserResource(Resource):
  @jwt_required()
  def get(self, id):
    obj= UserService.get_id(id)
    return jsonify(id=obj.id)