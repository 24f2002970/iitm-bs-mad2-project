import os
from celery import shared_task
from .database import db 
from jinja2 import Template
from sqlalchemy import or_, extract
from .models import Appointment, Patient, User, Doctor, Treatment
from .mails import send_email
import requests
import datetime
from datetime import timedelta
import csv



# task 1 - Download CSV report for User
# User(client) triggered async job


@shared_task(ignore_result=False, name="download_doctors_csv_report")
def csv_doctors_report():
    doctors= Doctor.query.all()

    csv_file_name= f"doctors_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    static_folder_path= os.path.join(os.getcwd(), "application", "static")
    os.makedirs(static_folder_path, exist_ok=True) # make only when it don't exist

    file_path= os.path.join(static_folder_path, csv_file_name)

    with open(file_path, "w", newline="") as csvfile:
        doctor_csv= csv.writer(csvfile, delimiter=",")
        sr_no=1


        doctor_csv.writerow(["Sr no", "User id","Name","Experience","Specialization","About","Dept id","Rating","Photo path","Blacklist","Id","Created at","Updated at"])

        for doctor in doctors:
            doctor_csv.writerow([sr_no, doctor.user_id,doctor.name,doctor.experience,doctor.specialization,doctor.about,doctor.dept_id,doctor.rating,doctor.photo_path,doctor.blacklist,doctor.id,doctor.created_at,doctor.updated_at])
            sr_no+=1
    
    return csv_file_name



@shared_task(ignore_result=False, name="download_patients_csv_report")
def csv_patients_report():
    patients= Patient.query.all()
    csv_file_name= f"patients_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    path= os.path.join(os.getcwd(), "application", "static")
    os.makedirs(path, exist_ok=True) # create if not exist

    file_path= os.path.join(path, csv_file_name)

    with open(file_path, "w", newline="") as csvfile:
        patient_csv= csv.writer(csvfile, delimiter=",")
        sr_no=1
        patient_csv.writerow(["Sr no", "User id","Name","Age","Blacklist","Id","Created at","Updated at"])

        for patient in patients:
            patient_csv.writerow([sr_no, patient.user_id,patient.name,patient.age,patient.blacklist,patient.id,patient.created_at,patient.updated_at])
            sr_no+=1
    return csv_file_name



@shared_task(ignore_results=False, name="download_appoint_csv_report")
def csv_appoints_report():
    Appointment_details= Appointment.query.all() 
    csv_file_name= f"appointments_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv" # appointments_12345.csv
    
    # get absolute static folder path
    static_folder= os.path.join(os.getcwd(),"application", "static")
    os.makedirs(static_folder, exist_ok=True) # create if not exist

    file_path = os.path.join(static_folder, csv_file_name)
    print(file_path)
 
    with open(file_path, "w", newline="") as csvfile:
        sr_no=1
        appoint_csv= csv.writer(csvfile, delimiter=',')
        appoint_csv.writerow(["Sr No", "Patient id", "Doctor id", "Appointment date", "Appointment start time", "Appointment end time", "Patient message", "Status", "Id", "Created at", "Updated at"])
        for a in Appointment_details:
            this_appoint= [sr_no, a.patient_id,a.doctor_id,a.appointment_date,a.appointment_s_time,a.appointment_e_time,a.patient_message,a.status,a.id,a.created_at,a.updated_at]
            appoint_csv.writerow(this_appoint)
            sr_no+=1

    return csv_file_name



@shared_task(ignore_result=False, name="patient_download_treatment_results")
def csv_treatment_report(patient_id):
    patient= Patient.query.get(patient_id)
    appoints= patient.appointments

    csv_file_name= f"patient_treatments_{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.csv"
    
    # get absolute static folder path
    static_folder_path= os.path.join(os.getcwd(), "application", 'static')

    # build a file there 
    os.makedirs(static_folder_path, exist_ok=True)

    file_path= os.path.join(static_folder_path, csv_file_name)

    with open(file_path, 'w', newline="") as csvfile:
        sr_no=1
        treat_csv= csv.writer(csvfile, delimiter=',')
        treat_header= ["Sr.No.", "Appointment id","Visit Type","Visit Date","Visit Time","Test Done","Diagnosis","Prescription","Status","Med_101","Med_011","Med_100","Med_001","Id","Created At","Updated At"]
        treat_csv.writerow(treat_header)

        for appoint in appoints:
            treat_list= appoint.treatments

            if treat_list:
                treat= treat_list[0]
                treat_csv.writerow([sr_no, treat.appointment_id,treat.visit_type,treat.visit_date,treat.visit_time,treat.test_done,treat.diagnosis,treat.prescription,treat.status,treat.med_101,treat.med_011,treat.med_100,treat.med_001,treat.id,treat.created_at,treat.updated_at])

                sr_no+=1

    return csv_file_name




# task 2- Monthly report sent via mail
# scheduled job via **crontab** (or period job)

@shared_task(ignore_results=False, name="monthly_report")
def monthly_report():
    doctors= Doctor.query.all()
    for doctor in doctors:
        user= User.query.get(doctor.user_id)
        doctors_data= {}
        doctors_data['name']= doctor.name
        doctors_data['username']=user.username
        doctors_data['email']= user.email
        doctors_data['current_month']= datetime.datetime.now().strftime("%B")

    

        doctor_checked_appoints= Appointment.query.filter(Appointment.doctor_id==doctor.id, Appointment.status=="checked", extract('month', Appointment.appointment_date)==datetime.datetime.now().month).all()
        doctor_unchecked_appoints= Appointment.query.filter(Appointment.doctor_id==doctor.id, Appointment.status=="unchecked",extract('month', Appointment.appointment_date)==datetime.datetime.now().month).all()

        uncheck_appoints=[]
        if doctor_unchecked_appoints:
            for a_unchecked in doctor_unchecked_appoints:
                appoint={}  
                appoint['patient_name']= a_unchecked.patient.name
                appoint['appointment_date']= a_unchecked.appointment_date
                appoint['appointment_s_time']= a_unchecked.appointment_s_time
                appoint['appointment_e_time']= a_unchecked.appointment_e_time
                appoint['patient_message']= a_unchecked.patient_message
                uncheck_appoints.append(appoint)


        doctors_data['doctor_unchecked_appoints']= uncheck_appoints
  
        appoint_info={"done_treats":[], "pending_treats":[]}
        for checked_appoint in doctor_checked_appoints:
            done_treatment= Treatment.query.filter(Treatment.appointment_id== checked_appoint.id, Treatment.status==True).one_or_none()
            pending_treatment= Treatment.query.filter(Treatment.appointment_id== checked_appoint.id, Treatment.status==False).one_or_none()
         
            treat={}
            if done_treatment:
                treat['patient_name']= checked_appoint.patient.name
                treat['visit_date']= done_treatment.visit_date
                treat['visit_time']= done_treatment.visit_time
                treat['test_done']= done_treatment.test_done
                treat['diagnosis']= done_treatment.diagnosis
                treat['prescription']= done_treatment.prescription
                treat['med_101']= done_treatment.med_101
                treat['med_011']= done_treatment.med_011
                treat['med_100']= done_treatment.med_100
                treat['med_001']= done_treatment.med_001
                appoint_info['done_treats'].append(treat)
            else:
                treat['patient_name']= checked_appoint.patient.name
                treat['visit_type']= pending_treatment.visit_type
                treat['visit_date']= pending_treatment.visit_date
                treat['visit_time']= pending_treatment.visit_time
                appoint_info['pending_treats'].append(treat)
        
        doctors_data["appoint_info"]= appoint_info
            


        mail_template="""
    <h3>Dear {{doctors_data.name}}</h3>
    <h4>The Month {{doctors_data.current_month}} Report!</h4>
    <h4>Checked Appointments:</h4>
        {% if doctors_data.appoint_info.done_treats %}
        <h5>
            Completed Treatments:
        </h5>
        <table>
            <tr>
                <th>Patient Name</th>
                <th>Visit Date</th>
                <th>Visit Time</th>
                <th>Test Done</th>
                <th>Diagnosis</th>
                <th>Prescription</th>
                <th>med_101</th>
                <th>med_011</th>
                <th>med_100</th>
                <th>med_001</th>
            </tr>
            {% for treat in doctors_data.appoint_info.done_treats %}
            <tr>
                <td>{{treat.patient_name}}</td>
                <td>{{treat.visit_date}}</td>
                <td>{{treat.visit_time}}</td>
                <td>{{treat.test_done}}</td>
                <td>{{treat.diagnosis}}</td>
                <td>{{treat.prescription}}</td>
                <td>{{treat.med_101}}</td>
                <td>{{treat.med_011}}</td>
                <td>{{treat.med_100}}</td>
                <td>{{treat.med_001}}</td>
            </tr>
            {% endfor %}
        </table>
        {% else %}
        <p>Not Any Checked Appointment Which Is Completed This Month!</p>
        {% endif %}

        {% if doctors_data.appoint_info.pending_treats %}
        <h5>
            Pending Treatments:
        </h5>
        <table>
            <tr>
                <th>Patient Name</th>
                <th>Visit Type</th>
                <th>Visit Date</th>
                <th>Visit Time</th>
            </tr>
            {% for treat in doctors_data.appoint_info.pending_treats %}
            <tr>
                <td>{{treat.patient_name}}</td>
                <td>{{treat.visit_type}}</td>
                <td>{{treat.visit_date}}</td>
                <td>{{treat.visit_time}}</td>
            </tr>
            {% endfor %}            
        </table>
        {% else %}
        <p>Not Any Checked Appointment Which Is Pending This Month!</p>

        {% endif %}

    {% if doctors_data.doctor_unchecked_appoints %}
    <h4>Unchecked Appointments:</h4>
    <table>
        <tr>
            <th>Patient Name</th>
            <th>Appointment Date</th>
            <th>Appointment Time</th>
            <th>Patient Message</th>
        </tr>
        {% for unchecked_a in doctors_data.doctor_unchecked_appoints%}
        <tr>
            <td>{{unchecked_a.patient_name}}</td>
            <td>{{unchecked_a.appointment_date}}</td>
            <td>{{unchecked_a.appointment_s_time}}- {{unchecked_a.appointment_e_time}}</td>
            <td>{{unchecked_a.patient_message}}</td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p>Not Any Unchecked Appointment This Month</p>

    {% endif %}

    <p>Visit our site at http://127.0.0.5173 for details.</p>
    <h5>Regards</h5>
    <h5>HMS System</h5>
    <h5>IITM BS Degree</h5>
"""

        message= Template(mail_template).render(doctors_data= doctors_data)
        send_email(user.email, subject= "Monthly card details Report", message=message)

    return "Monthly reports sent"



# task3 - Card generation update sent via g-chat webhook
#  Backend (endpoint)  triggered async job (like if doctor has checked a appointment , the message will be sent to that corresponding patient)

# note ; so when ever any change in the status of appointment this should be get triggered

@shared_task(ignore_results=False, name= 'generate_msg')
def generate_msg():


    appoints= Appointment.query.filter(Appointment.appointment_date== datetime.datetime.today().date().strftime("%Y-%m-%d")).all()

    today= datetime.datetime.today().date().strftime("%Y-%m-%d")
    text=f"Today's {today} Patients Appointments Detail:\n\n"

    for appoint in appoints:
        text+= f"\n Appointment Id:{appoint.id} | Patient Name:{appoint.patient.name} | Doctor Name:{appoint.doctor.name} | Time:{appoint.appointment_s_time}-{appoint.appointment_e_time}\n"

    
    text+=f"\n\nPlease attend the appointment at the scheduled time."
    text+= f"\nCheck the app at http://127.0.0.1:5173"


    response= requests.post("https://chat.googleapis.com/v1/spaces/AAQAhUTWtTQ/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=ZTewFxm8SQo6Dd2P7emCVoPcqFk4_wiZtWxwX-5q1CA", json={"text":text})
    # so in above you can see, currently we are at backend and calling/requesting to another backend (that is google chat api, which allows us to sent a chat message to g-space)
    # will seee how to create new g-space (this is basically webhook)
    # so when every you backend try to communicate with another backend this may possible by using web-hook
    
    return "The delivery is sent to patient"
