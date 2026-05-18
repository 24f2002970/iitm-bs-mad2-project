from flask import jsonify
# from flask_restful import Resource
from flask_restx import Resource
from application.models import db, Patient, Doctor, Appointment, DoctorAvailability, Treatment, Department
from resources.auth_resource import role_required, jwt_required
from datetime import datetime
from sqlalchemy import func, extract
import calendar



class AdminDashboardData(Resource):
    @role_required("admin")
    def get(self):
        next_7_avail_depts_docts= DoctorAvailability.query.filter(DoctorAvailability.date>datetime.now()).join(Doctor, DoctorAvailability.doct_id == Doctor.id).join(Department, Department.id==Doctor.dept_id).with_entities(DoctorAvailability.date, Department.dept_name, func.count()).group_by(DoctorAvailability.date, Department.dept_name).all()
        months_appoints= Appointment.query.filter(extract('year',Appointment.appointment_date)==datetime.now().year).with_entities(extract("month", Appointment.appointment_date), func.count()).group_by(extract("month", Appointment.appointment_date)).all()

        treatment_status_counts= Treatment.query.with_entities(Treatment.status, func.count()).group_by(Treatment.status).all()
        appoints_status_counts= Appointment.query.with_entities(Appointment.status, func.count()).group_by(Appointment.status).all()


        next_7_avail_depts_docts_list= []
        months_appoints_counts={}

        for (date, dept, freq) in next_7_avail_depts_docts:
            date= datetime.strftime(date, "%Y-%m-%d")
            next_7_avail_depts_docts_list.append({"date":date, "dept":dept, "freq":freq})

        for (month_no, number_of_appoints) in months_appoints:
            months_appoints_counts[calendar.month_name[month_no]]=number_of_appoints

        treatment_status_info={}
        for (status, count) in treatment_status_counts:
            if status==True:
                treatment_status_info['completed']= count
            else:
                treatment_status_info['pending']= count

        appoints_status_info={}
        for (status, count) in appoints_status_counts:
            if status=="checked":
                appoints_status_info['checked']= count
            elif status=="unchecked":
                appoints_status_info['unchecked']= count
            else:
                appoints_status_info['cancel']= count


        

        return jsonify(next_7_avail_depts_docts=next_7_avail_depts_docts_list, months_appoints_counts= months_appoints_counts, treatment_status_info= treatment_status_info, appoints_status_info=appoints_status_info)