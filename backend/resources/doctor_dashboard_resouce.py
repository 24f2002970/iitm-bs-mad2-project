from flask import jsonify
# from flask_restful import Resource
from flask_restx import Resource
from resources.auth_resource import role_required
from application.models import Doctor, Appointment, Treatment, db
from sqlalchemy import func, distinct, desc



class DoctorDashboardData(Resource):
    # @role_required('doctor')
    def get(self, id):
        doctor= Doctor.query.get(id)
        appoints_with_status= Appointment.query.filter(Appointment.doctor_id==id).with_entities(Appointment.status, func.count()).group_by(Appointment.status).all()
        treatment_with_status= Treatment.query.join(Appointment,Treatment.appointment_id==Appointment.id).filter(Appointment.doctor_id==id).with_entities(Treatment.status, func.count().label("count")).group_by(Treatment.status).all()

        patients_tried_interact= (Appointment.query.filter(Appointment.doctor_id==id).with_entities(func.count(distinct(Appointment.patient_id)).label("count")).scalar())
        checked_patients= (Appointment.query.filter(Appointment.doctor_id==id, Appointment.status=="checked").with_entities(func.count(distinct(Appointment.patient_id)).label("count")).scalar())

        overall_rank_table= Doctor.query.with_entities(Doctor.id, func.rank().over(order_by=[desc(Doctor.rating), desc(Doctor.experience)]).label("rank")).subquery()
        doctor_overall_rank= (db.session.query(overall_rank_table.c.rank).filter(overall_rank_table.c.id==id).scalar())

        dept_wise_rank_table= Doctor.query.filter(Doctor.dept_id==doctor.dept_id).with_entities(Doctor.id, func.rank().over(order_by=[desc(Doctor.rating), desc(Doctor.experience)]).label("rank")).subquery()
        doctor_dept_rank= (db.session.query(dept_wise_rank_table.c.rank).filter(dept_wise_rank_table.c.id==id).scalar())

        appoints_with_status_data={}
        for (status, count) in appoints_with_status:
            appoints_with_status_data[status]= count

        appoints_with_status_data['checked']= appoints_with_status_data.get("checked", 0)
        appoints_with_status_data['unchecked']= appoints_with_status_data.get("unchecked", 0)
        appoints_with_status_data['cancel']= appoints_with_status_data.get("cancel", 0)
         



        treatment_with_status_data={}
        for (status, count) in treatment_with_status:

            if status:
                treatment_with_status_data['done']= count
            else:
                treatment_with_status_data['pending']= count

        treatment_with_status_data['done']=treatment_with_status_data.get('done', 0)
        treatment_with_status_data['pending']=treatment_with_status_data.get('pending', 0)






        return jsonify(appoints_with_status_data= appoints_with_status_data, treatment_with_status_data= treatment_with_status_data, patients_tried_interact= patients_tried_interact, checked_patients=checked_patients, rating=doctor.rating, doctor_overall_rank=doctor_overall_rank, doctor_dept_rank=doctor_dept_rank)