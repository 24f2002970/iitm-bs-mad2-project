# from flask_restful import Api
from flask_restx import Api
from flask import Blueprint

from resources.doctorAvailability_resource import DoctorAvailabilityResource, DoctorAvailabilityByIdResouce
from resources.patient_resource import PatientListResources, PatientResource,PatientsCompleteResource, addPatientBlacklist, patientDoctorHist
from resources.doctor_resource import DoctorListResource,DoctorCompleteListResource, DoctorResource,addDoctorBlacklist
from resources.appointment_resource import AppointmentResource, AppointmentListResource,AppointmentCompleteListResouce,makeAppointChecked,makeAppointCancel
from resources.user_resource import UserResource
from resources.doctor_dashboard_resouce import DoctorDashboardData
from resources.department_resource import DepartmentListResource, DepartmentDoctors
from resources.treatment_resource import TreatmentListResource, TreatmentResource
from resources.front_page_resource import FrontpageResource
from resources.admin_dashboard_resource import AdminDashboardData
from resources.celery_backend_resource import celery_bp

api_bp= Blueprint('api', __name__, url_prefix="/api")

api= Api(api_bp, title="Hospital API", version="1.0")


api.add_resource(PatientsCompleteResource, "/patients")
api.add_resource(PatientListResources, "/patients/top_6")
api.add_resource(PatientResource, "/patient/<int:id>")


api_bp.add_url_rule("/patient/<int:id>/blacklist", view_func=addPatientBlacklist, methods=['Get'])
api_bp.add_url_rule("/patient/<int:patient_id>/doctor/<int:doctor_id>/history", view_func=patientDoctorHist, methods=["GET"])


api.add_resource(DoctorCompleteListResource, "/doctors")
api.add_resource(DoctorListResource, "/doctors/top_6", "/doctor_create")
api.add_resource(DoctorResource, "/doctor/<int:id>")

api_bp.add_url_rule("/doctor/<int:id>/blacklist", view_func=addDoctorBlacklist, methods=["Get"])


api.add_resource(AppointmentCompleteListResouce, "/appointments")
api.add_resource(AppointmentListResource, "/appointments/top_6", "/appointment_create")
api.add_resource(AppointmentResource,"/appoint/<int:id>")


api_bp.add_url_rule("/appoint/<int:id>/checked", view_func=makeAppointChecked, methods=["PATCH"])
api_bp.add_url_rule("/appoint/<int:id>/cancel", view_func=makeAppointCancel, methods=["PATCH"])
                                                                  

api.add_resource(DoctorAvailabilityResource, "/availability/<int:doctor_id>")
api.add_resource(DoctorAvailabilityByIdResouce, "/availabilityById/<int:id>")



api.add_resource(UserResource, "/user/<int:id>")


api.add_resource(DepartmentListResource, "/departments")
api.add_resource(DepartmentDoctors, "/department/<int:depart_id>/doctors")



api.add_resource(TreatmentResource, "/treatment/<int:id>")
api.add_resource(TreatmentListResource, "/createTreatment")



api.add_resource(FrontpageResource, "/front_page_data")

api.add_resource(AdminDashboardData, "/admin_dashboard_data")

api.add_resource(DoctorDashboardData, "/<int:id>/doctor_dashboard_data")