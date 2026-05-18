from flask import jsonify, json
# from flask_restful import Resource
from flask_restx import Resource
from sqlalchemy import func
from application.models import Patient, Doctor, Appointment, Department
from application.caching import cache


## for /front_page_data -> get method

class FrontpageResource(Resource):
    @cache.cached(timeout=60)
    def get(self):
        patients_c= Patient.query.count()
        doctors_dept_c= Doctor.query.with_entities(Doctor.dept_id, func.count()).group_by(Doctor.dept_id).all()
        appoints_c= Appointment.query.count()

        depart_doct_count={}
        total_docts=0
        for dept_c in doctors_dept_c:
            dept= Department.query.get(dept_c[0])
            depart_doct_count[dept.dept_name]= dept_c[1]
            total_docts+= dept_c[1]


        return jsonify(patients_c= patients_c,total_docts_c= total_docts, depart_doct_count= depart_doct_count , appoints_c=appoints_c)

