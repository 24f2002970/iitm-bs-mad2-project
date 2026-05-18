## if we import somethings here(__init__.py file) like "" from services.products_service import ProductService "" then in othere 
## folder outside it we don't need to import ProductSevice like that we can do it directly like -> sevices import ProductService


from services.user_service import UserService
from services.doctor_service import DoctorService
from services.patient_service import PatientService
from services.appointment_service import AppointmentService
from services.treatment_service import TreatmentService
from services.department_service import DepartmentService
from services.doctor_availability_service import DoctorAvailabilityService




