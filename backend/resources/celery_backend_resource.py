import os
from flask import current_app as app, Blueprint, send_from_directory
from resources.auth_resource import jwt_required, role_required
from application.tasks import csv_appoints_report, csv_doctors_report, csv_patients_report, monthly_report, generate_msg, csv_treatment_report
from celery.result import AsyncResult

# now create the endpoints which will trigger these tasks

celery_bp= Blueprint('celery', __name__, url_prefix= "/api/celery")


@celery_bp.route("/download_csv/<string:task_id>")
@jwt_required()
def download_csv(task_id):
    result= AsyncResult(task_id)

    static_folder_path= os.path.join(os.getcwd(), "application", "static")
    return send_from_directory(static_folder_path, result.result) # result.result will give file name

# for polling
@celery_bp.route("/task_status/<string:task_id>")
def task_status(task_id):
    result= AsyncResult(task_id)

    return {
        "status":result.status,
        "result":result.result if result.ready() else None
    }


@celery_bp.route("/export_appointments_csv")
@role_required("admin")
def export_appoints():
    result= csv_appoints_report.delay() # give you a async obj which you should not return
    # val= result.get(timeout=10)
    
    return {
        "status":result.status,
        "task_id":result.id
    }

@celery_bp.route("/export_patients_csv")
@role_required("admin")
def export_patients():
    result= csv_patients_report.delay()

    return {
        "task_id":result.id,
        "status":result.status
    }

@celery_bp.route("/export_doctors_csv")
@role_required("admin")
def export_doctors():
    result= csv_doctors_report.delay()

    return {
        "task_id":result.id,
        "status":result.status
    }

@celery_bp.route("/export_treatments_csv/<int:patient_id>")
@jwt_required()
def export_treatment(patient_id):
    result= csv_treatment_report.delay(patient_id)

    return {
        "task_id":result.id,
        "status":result.status
    }




# this of monthly_report task
@celery_bp.route("/send_mail")
def send_mail():
    result= monthly_report.delay()

    return {
        "task_id":result.id,
        "status":result.status
    }



# for g-space message sending (now i have taken a eg)

@celery_bp.route("/send_g_space")
def send_g_space():
    result= generate_msg.delay(username= "aditya", appointment_date= "2006-03-24")

    return {
        "task_id":result.id,
        "status":result.status
    }

