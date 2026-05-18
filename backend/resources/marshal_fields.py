from flask_restful import fields




doctor_availability_fields= {
  "id":fields.Integer,
  "date":fields.String,
  "first_shift":fields.String,
  "sec_shift":fields.String,
}



treatment_fields={
  "id":fields.Integer,
  "appointment_id":fields.Integer,
  "visit_type":fields.String,
  "visit_date":fields.String,
  "visit_time":fields.String,
  "test_done":fields.String,
  "diagnosis":fields.String,
  "prescription":fields.String,
  "status":fields.Boolean,
  "med_101":fields.String,
  "med_011":fields.String,
  "med_100":fields.String,
  "med_001":fields.String,
}



appointment_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "patient_id":fields.Integer,
  "doctor_id":fields.Integer,
  "appointment_date": fields.String,
  "appointment_s_time": fields.String,
  "appointment_e_time": fields.String,
  "patient_message":fields.String,
  "status":fields.String,
  "doctor_avail_id":fields.Integer,
  "doctor_shift":fields.String,
  "doctor":fields.Nested({
    "id":fields.Integer,
    "user_id":fields.Integer,
    "name":fields.String,
    "experience":fields.String,
    "specialization":fields.String,
    "about":fields.String,
    "dept_id":fields.Integer,
    "rating":fields.Float,
    "photo_path":fields.String,
    "blacklist":fields.Boolean,
    "department":fields.Nested({
      "id":fields.Integer,
      "dept_name":fields.String,
      "description": fields.String
    }),
    "user":fields.Nested({"id":fields.Integer})
  }),
  "patient":fields.Nested({
    "id":fields.Integer,
    "user_id":fields.Integer,
    "name":fields.String,
    "age":fields.String,
    "blacklist":fields.Boolean,
    "user":fields.Nested({"id":fields.Integer})
  }),
  "treatments":fields.List(fields.Nested(treatment_fields)),
  "doctor_availability":fields.Nested(doctor_availability_fields)
}


patient_fields={
  'id':fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "user_id": fields.Integer,
  "name": fields.String,
  "age":fields.Integer,
  "blacklist": fields.Boolean,
  "user":fields.Nested({"id":fields.Integer, "username":fields.String, "email":fields.String})
}

patient_with_appointments_fields= {
  'id':fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "user_id": fields.Integer,
  "name": fields.String,
  "age":fields.Integer,
  "blacklist": fields.Boolean,
  "appointments": fields.List(fields.Nested(appointment_fields)),
  "user":fields.Nested({"id":fields.Integer, "username":fields.String, "email":fields.String, "password":fields.String})
}

doctor_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "user_id":fields.Integer,
  "name":fields.String,
  "experience":fields.String,
  "specialization":fields.String,
  "about":fields.String,
  "dept_id":fields.Integer,
  "rating":fields.Float,
  "photo_path":fields.String,
  "blacklist":fields.Boolean,
  "user":fields.Nested({"id":fields.Integer}),
  "department":fields.Nested({
    "id":fields.Integer,
    "dept_name":fields.String,
    "description": fields.String
  }),
  "availabilities":fields.List(fields.Nested(doctor_availability_fields))
}

doctor_with_appointments_fields ={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "user_id":fields.Integer,
  "name":fields.String,
  "experience":fields.String,
  "specialization":fields.String,
  "about":fields.String,
  "dept_id":fields.Integer,
  "rating":fields.Float,
  "photo_path":fields.String,
  "blacklist":fields.Boolean,
  "user":fields.Nested({"id":fields.Integer, "username":fields.String, "email":fields.String}),
  "department":fields.Nested({
    "id":fields.Integer,
    "dept_name":fields.String,
    "description": fields.String
  }),
  "appointments":fields.List(fields.Nested(appointment_fields)),
  "availabilities":fields.List(fields.Nested(doctor_availability_fields))
}



department_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "dept_name":fields.String,
  "description":fields.String,
}


department_with_doctors_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "dept_name":fields.String,
  "description":fields.String,
  "doctors":fields.Nested(doctor_fields)
}



treatment_with_appoint_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "appointment_id":fields.Integer,
  "visit_type":fields.String,
  "visit_date":fields.String,
  "visit_time":fields.String,
  "test_done":fields.String,
  "diagnosis":fields.String,
  "prescription":fields.String,
  "status":fields.Boolean,
  "med_101":fields.String,
  "med_011":fields.String,
  "med_100":fields.String,
  "med_001":fields.String,
  "appointment":fields.Nested(appointment_fields)
}




user_fields={
  "id":fields.Integer,
  "created_at":fields.String,
  "updated_at":fields.String,
  "username":fields.String,
  "email":fields.String,
  "role":fields.String,
  "doctor":fields.Nested(doctor_with_appointments_fields),
  "patient":fields.Nested(patient_with_appointments_fields)
}