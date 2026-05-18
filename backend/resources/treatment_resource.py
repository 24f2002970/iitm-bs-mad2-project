from flask import jsonify, request
from flask_restful import reqparse
# from flask_restful import Resource
from flask_restx import Resource
from resources.auth_resource import role_required
from services import TreatmentService


parser= reqparse.RequestParser()

parser.add_argument("appointment_id", type= int, required=True)
parser.add_argument("visit_type", type=str, required=True)
parser.add_argument("visit_date", type=str, required=True)
parser.add_argument("visit_time", type=str, required=True)
parser.add_argument("test_done", type=str)
parser.add_argument("diagnosis", type=str)
parser.add_argument("prescription", type=str)
parser.add_argument("status", type=bool, required=True)
parser.add_argument("med_101", type=str)
parser.add_argument("med_011", type=str)
parser.add_argument("med_100", type=str)
parser.add_argument("med_001", type=str)


class TreatmentResource(Resource):
  @role_required("doctor")
  def patch(self, id):
    data= request.get_json()
    data["id"]= id

    print(data)
    res= TreatmentService.update(data)

    if not res:
      return jsonify(message= f"Unable to update treatment of id {id}."), 404
    
    return jsonify(message='Treatment successfully updated!')



class TreatmentListResource(Resource):

  @role_required("doctor")
  def post(self):
    data= parser.parse_args()
    res= TreatmentService.create(data)

    if not res:
      return jsonify(message="The treatment is not created, due to not according attributes!"), 404 
    
    return jsonify(message="Treatment is successfully created!")
