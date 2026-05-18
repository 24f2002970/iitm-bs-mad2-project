from flask_restful import marshal
# from flask_restful import Resource
from flask_restx import Resource
from resources.auth_resource import jwt_required
from services import DepartmentService
from resources.marshal_fields import department_fields, department_with_doctors_fields
from application.caching import cache

@cache.memoize(timeout=60)
def get_dept(depart_id):
  depart= DepartmentService.get_by_id(depart_id)

  if not depart:
    return None
  
  return marshal(depart, department_with_doctors_fields)

class DepartmentDoctors(Resource):
  @jwt_required()
  def get(self, depart_id):
    depart= get_dept(depart_id)

    if not depart:
      return {"message":f"Not able to fetch Department with department id {depart_id}."}

    return depart


# for getting all the department ;; /departments
class DepartmentListResource(Resource):
  @cache.cached(timeout=60)
  @jwt_required()
  def get(self):
    departs= DepartmentService.get_all()
    return marshal(departs, department_fields)

