<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';

  export default {
    data(){
      return {
        data:null,
        // dept_doct_data:null,
        data_loading:false,
        patients_c:null,
        doctors_c:null,
        appoints_c:null
      }
    },
    methods:{

      async get_frontend_data(){
        try{
          this.data_loading=true
          const res= await axios.get("http://127.0.0.1:5000/api/front_page_data", {
            "headers":{
              "Access-Control-Allow-Origin":"*",
              "Content-Type": "application/json"
            }
          })

          this.data = res?.data

        }catch(e){
          alert(`Something went wront during fetching data of frontend!\n ${e}`)
        }finally{
          this.data_loading=false
        }
      },

      animateValue(start, end, duration, key){

// 1. What is a Frame? -> A frame is one screen update.;; Your monitor redraws the screen many times per second. (often 60 frames per second (60 FPS));; Because these numbers change every frame, it looks smooth.
// requestAnimationFrame(step) -> tell ; “Run this function before the next frame is drawn.”;; there is two window.requestAnimationFrame call why -> The second one starts the animation and The first one continues the animation tell “Animation is not finished yet, run step() again on the next frame.” until (progress>=1)
// why we start by using requestAnimationFrame;; why not directly -> The key reason is because the step function needs the timestamp that the browser provides, and that only comes from requestAnimationFrame.

        let startTime=null; 

        const step= (timestamp)=>{
          if (!startTime) startTime=timestamp;

          const progress= Math.min((timestamp-startTime)/duration, 1);

          this[key]= Math.floor(progress*(end-start)+start);

          if (progress<1){
            window.requestAnimationFrame(step);
          }

        };
        window.requestAnimationFrame(step)
      }
    },
    async mounted(){
      await this.get_frontend_data()

      if (this.data){
        this.animateValue(0, this.data.patients_c, 1000, "patients_c") // want duration 1000ms or 1s so let end =20, start=0 then patients: 0 → 20 in 1 second
        this.animateValue(0, this.data.total_docts_c, 1000, "doctors_c")
        this.animateValue(0, this.data.appoints_c, 1000, "appoints_c")
      }

    }
}
</script>

<template>
  <div class="front">
    <div class="container-fluid">
      <div class="row my-4">
        <section class="col-md-8">
          <div class="container-fluid mb-4 bg-primary bg-opacity-25 rounded-3 shadow-sm">
            <div class="row px-4 py-4 gap-2">
              <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                <div v-if="data_loading===false" class="p-3">
                  <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-person-heart"></i></span>
                  <p class="fs-4 mt-2 fw-bolder">{{ patients_c }}+</p>
                  <p class="fs-5">Happy Patients</p>
                </div>
                <div v-else class="text-center">
                  <div class="spinner-border text-primary"></div>
                </div>
              </div>
              <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                <div v-if="data_loading===false" class="p-3">
                  <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-person-gear"></i></span>
                  <p class="fs-4 mt-2 fw-bolder">{{ doctors_c }}+</p>
                  <p class="fs-5">Expert Doctors</p>
                </div>
                <div v-else class="text-center">
                  <div class="spinner-border text-primary"></div>
                </div>
              </div>
              <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                <div v-if="data_loading===false" class="p-3">
                  <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-layout-text-window-reverse"></i></span>
                  <p class="fs-4 mt-2 fw-bolder">{{ appoints_c }}+</p>
                  <p class="fs-5">Appointments</p>
                </div>

                <div v-else class="text-center">
                  <div class="spinner-border text-primary"></div>
                </div>
              </div>
            </div>
            <div class="row px-4 pb-4 gap-2">
              <div v-if="data" v-for="(value,dept) in data.depart_doct_count" class="col p-4 bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                <p class="fs-5 fw-semibold text-primary">{{ dept}}</p>
                <p class="fs-5">Total number of doctors: <span class="fw-bolder">{{value}}+</span></p>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
          </div>
          <div class="intro-background"></div>
          <div class="text-center">
            <p class="fs-4">WELCOME TO HOSPITAL MANAGEMENT SYSTEM.</p>
            <p class="fs-4 text-primary">One Stop Digital Healthcare Solutions for Clinics & Hospitals</p>
          </div>
          <div class="text-center me-5">
            <RouterLink to="/register" class="btn btn-primary fs-5"><span class="text-success pe-2"><i class="bi bi-calendar-check-fill"></i></span><span class="text-dark">Book Appointment</span></RouterLink>
          </div>

          <div class="d-flex justify-content-evenly mt-5 mb-2">
            <div class=""><span class="p-2 text-success fs-5 bg-secondary bg-opacity-25 rounded-3 shadow-sm"><i class="bi bi-shield-fill-plus"></i></span><span class="fw-semibold ms-2">HIPAA</span></div>
            <div><span class="p-2 text-success fs-5 bg-secondary bg-opacity-25 rounded-3 shadow-sm"><i class="bi bi-clock-fill"></i></span><span class="fw-semibold ms-2">24/7</span></div>
            <div><span class="p-2 text-success fs-5 bg-secondary bg-opacity-25 rounded-3 shadow-sm"><i class="bi bi-activity"></i></span><span class="fw-semibold ms-2">Instant Access</span></div>
          </div>
                 
        </section>
        <div class="col-6 col-md-4">
          <section class="">
            <div class="card intro-page mb-3" style="max-width: 1100px;;">
              <img src="/intro_patient_portal_pic.jpg" alt=""
                class="img-fluid rounded-start">
              <div class="card-body">
                <h5 class="card-title">Patient Portal</h5>
                <p class="card-text">Find the right doctor with ease — search by
                  <strong>department</strong>,<strong>experience</strong>, or <strong>ratings.</strong>
                </p>
                <p class="card-text">Check real-time <strong>doctor availability</strong> for the next 7 days and book an
                  appointment at your preferred time.</p>
                <p class="card-text">Add a short note for the doctor and choose <strong>online</strong> or
                  <strong>in-person</strong> consultation as you prefer.
                </p>
                <p class="card-text"><small class="text-body-secondary">Your health journey starts with one click.</small>
                </p>
              </div>
            </div>
          </section>
          <section class="mb-5">
            <div class="card intro-page mb-3" style="max-width: 1100px;;">
              <img src="/intro_doct_portal_pic.jpg" alt=""
                class="img-fluid rounded-start" style="max-height: 300px;">
              <div class="col-md-8">
                <div class="card-body">
                  <h5 class="card-title">Doctor Portal</h5>
                  <p class="card-text">Easily manage your upcoming schedule, update weekly availability, and handle patient
                    appointments seamlessly.</p>
                  <p class="card-text">Choose between <strong>in-person</strong> or <strong>online consultations</strong>,
                    view your assigned bookings, and record each diagnosis efficiently.</p>
                  <p class="card-text">Add <strong>test details, prescriptions</strong>, and <strong>treatment
                      notes</strong> — all in one secure place.</p>
                  <p class="card-text"><small class="text-body-secondary">Simplify your schedule. Focus on care.</small>
                  </p>
                </div>
              </div>
            </div>
          </section>
        </div>
      </div>
    </div>
  </div>
</template>

<style>
  front {
      background: #6ec2ff;
      background: linear-gradient(90deg, rgba(110, 194, 255, 0.9) 0%, rgba(234, 196, 255, 0.96) 100%);
      background-repeat: repeat;
      background-size: auto, cover;
  }


  .intro-page {
    background: rgba(255, 208, 194, 0.15);
    /* semi-transparent white */
    backdrop-filter: blur(2px);
    /* blur the background behind the card */
    -webkit-backdrop-filter: blur(2px);
    border-radius: 1rem;
  }

  .intro-background {
    height: 80vh;
    background-image: url('/intro_page.jpg');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-color: rgba(0, 0, 0, 0.3);
    border-radius: 30px;
    box-shadow: 0 0 15px rgba(0, 0, 0, 0.2);
    ;
  }
</style>


<!--           <div class="fs-3">
            <p>One Stop
              Digital Healthcare
              Solutions for Clinics
              & Hospitals</p>
          </div> -->