import { createRouter, createWebHistory } from "vue-router";
import FrontPage from "@/pages/FrontPage.vue";
import Registor from "@/pages/Registor.vue";


const routes = [
  {
    path: "/",
    component: FrontPage,
    meta: {
      layout: "public"
    }
  },
  {
    path: "/login",
    component: () => import("@/pages/Login.vue"),
    meta: {
      layout: "login_page"
    }
  },
  {
    path: "/register",
    component: Registor,
    meta: {
      layout: "registor_page"
    }
  },
  {
    path: "/admin_dashboard",
    component: () => import("@/pages/AdminDashboard.vue"),
    redirect: "/admin_dashboard/doctorSearch",
    children: [
      {
        path: "patientSearch",
        name: "patients",
        component: () => import("@/pages/AdminPatientSearch.vue")
      },
      {
        path: "doctorSearch",
        name: "doctors",
        component: () => import("@/pages/AdminDoctorSearch.vue")
      },
      {
        path: "appointmentSearch",
        name: "appointments",
        component: () => import("@/pages/AdminSearchAppoint.vue")
      }
    ],
    meta: {
      layout: "admin_page",
      requiresAuth: true
    }
  },
  {
    path: "/doctor_dashboard",
    component: () => import("@/pages/DoctorDashboard.vue"),
    redirect: "/doctor_dashboard/upcoming_appointments",
    children: [
      {
        path: "upcoming_appointments",
        name: "appoints",
        component: () => import("@/pages/DoctorUpcomingAppoints.vue")
      },
      {
        path: "assign_patients",
        name: "assign_patients",
        component: () => import("@/pages/DoctorAssignPatients.vue")
      }
    ],
    meta: {
      layout: "doctor_page",
      requiresAuth: true
    }
  },
  {
    path: "/patient_dashboard",
    component: () => import("@/pages/PatientDashboard.vue"),
    children: [
      {
        path: "aboutDepartment",
        name: "patient_depart_detail",
        component: () => import("@/pages/PatientDepartDetail.vue"),
      }
    ],
    meta: {
      layout: "patient_page",
      requiresAuth: true
    }
  },
  {
    path: "/addEditDoctor",
    children: [
      { path: "", component: () => import("@/pages/AdminAddNewDoctor.vue") },
      { path: ":id", component: () => import("@/pages/AdminDoctorUpdate.vue") }
    ],
    meta: {
      layout: "",
      requiresAuth: true
    }
  },
  {
    path: "/patientHist/:patient_id", children: [
      { path: "", component: () => import("@/pages/PatientCompleteHist.vue") },
      { path: "doctor/:doctor_id", component: () => import("@/pages/PatientDoctorHist.vue") }
    ]
  },
  {
    path: "/patientEditProfile/:patient_id", component: () => import("@/pages/PatientEditProfile.vue")
  },
  {
    path: "/doctor/patientDiagnosis/:appoint_id", component: () => import("@/pages/DoctorPatientDiagnosis.vue")
  }
]


export const router = createRouter({
  history: createWebHistory(),
  routes
})