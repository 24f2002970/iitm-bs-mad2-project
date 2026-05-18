<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';
import { Bar } from 'vue-chartjs';
import { Chart } from 'chart.js';
import DoctorAvailability from '@/pages/DoctorAvailability.vue';
import DoctorUpcomingAppoints from '@/pages/DoctorUpcomingAppoints.vue';


export default {
    components:{
        Bar,
        DoctorAvailability
    },
    data(){
        return {
            doctor:null,
            doctor_id:null,
            doctor_id_loading:false,
            front_data:null,
            appoints_status_data:{
                type:'bar',
                labels:null,
                datasets:[{
                    label:"Appointments Status Counts",
                    data:null,
                    backgroundColor:[
                        'rgba(255, 99, 132, 0.5)',
                        'rgba(255, 159, 64, 0.5)',
                        'rgba(255, 205, 86, 0.5)',
                        'rgba(75, 192, 192, 0.5)',
                        'rgba(54, 162, 235, 0.5)',
                        'rgba(153, 102, 255, 0.5)',
                        'rgba(201, 203, 207, 0.5)'
                    ],
                    borderColor:[
                        'rgb(255, 99, 132)',
                        'rgb(255, 159, 64)',
                        'rgb(255, 205, 86)',
                        'rgb(75, 192, 192)',
                        'rgb(54, 162, 235)',
                        'rgb(153, 102, 255)',
                        'rgb(201, 203, 207)'
                    ],
                    borderWidth:1
                }]
            },
            options_for_appoints_status:{
                responsive:true,
                scales:{
                    x:{
                        ticks:{
                            color:"black",
                            precision:0 //forces integer (no decimal places)
                        }
                    },
                    y:{
                        ticks:{
                            color:"black",
                        }
                    },
                },
                indexAxis:"y"
            },
            treatment_status_data:{
                type:"bar",
                labels:null,
                datasets:[{
                    label:"Treatment Status Counts",
                    data:null,
                    backgroundColor:[
                        'rgba(255, 99, 132, 0.5)',
                        'rgba(255, 159, 64, 0.5)',
                        'rgba(255, 205, 86, 0.5)',
                        'rgba(75, 192, 192, 0.5)',
                        'rgba(54, 162, 235, 0.5)',
                        'rgba(153, 102, 255, 0.5)',
                        'rgba(201, 203, 207, 0.5)'
                    ],
                    borderColor:[
                        'rgb(255, 99, 132)',
                        'rgb(255, 159, 64)',
                        'rgb(255, 205, 86)',
                        'rgb(75, 192, 192)',
                        'rgb(54, 162, 235)',
                        'rgb(153, 102, 255)',
                        'rgb(201, 203, 207)'
                    ],
                    borderWidth:1
                }]
            },
            options_for_treatment_status:{
                responsive:true,
                scales:{
                    x:{
                        ticks:{
                            color:"black"
                        }
                    },
                    y:{
                        ticks:{
                            color:"black",
                            precision:0 //forces integer (no decimal places)
                        }
                    }
                }
            }
        }
    },
    computed:{
        ...mapStores(useUserStore)
    },

    methods:{
        async getId(id){
            try{
                this.doctor_id_loading=true
                const res= await axios.get(`http://127.0.0.1:5000/api/user/${id}`, {
                "headers":{
                    "Content-Type":"application/json",
                    "Access-Control-Allow-Origin":"*",
                    "Authorization":`Bearer ${this.userStore.token}`
                }
                })

                const role_id= res.data?.id ?? null

                this.userStore.doctor_id = role_id 
                this.userStore.setRoleId(role_id)
                this.doctor_id= role_id

            }catch(e){
                alert(`Not getting any response from user resource api!\n, ${e}`)
            }finally{
                this.doctor_id_loading=false
            }
        },

        async fetchDoctor(id){
            this.loading=true
            try{
                const res= await axios.get(`http://127.0.0.1:5000/api/doctor/${id}`, {
                    "headers":{
                        "Content-Type":"application/json",
                        "Access-Control-Allow-origin":"*",
                        "Authorization":`Bearer ${localStorage['token']}`
                    }
                })
                this.doctor= res.data ||null

            }catch(e){
                alert(`Not getting any response from user resource api!\n, ${e}`)
            }finally{
                this.loading=false
            }
        },

        async getDoctorData(){
            try{
                const res= await axios.get(`http://127.0.0.1:5000/api/${this.userStore.doctor_id}/doctor_dashboard_data`,{
                    "headers":{
                        "Content-Type":"application/json",
                        "Access-Control-Allow-Origin":"*",
                        "Authorization":`Bearer ${this.userStore.token}`
                    }
                })
                this.front_data= res?.data

            }catch(e){
                alert(`Something went wrong during asking Doctor Dashboard data from backend!\n ${e}`)
            }
        }
    },

    async mounted(){

        const user=this.userStore.user || null 
        if (!user || !this.userStore.token) return this.$router.push("/login")

        
        if (user.id && user.role==="doctor"){
            await this.getId(user.id)
            if (localStorage['doctor_id']){
                await this.fetchDoctor(localStorage['doctor_id'])
            }

        }    

     

        if (this.userStore.doctor_id){
            await this.getDoctorData()
        }

        if (this.front_data){
            this.appoints_status_data.labels= Object.keys(this.front_data.appoints_with_status_data)
            this.appoints_status_data.datasets[0].data= Object.values(this.front_data.appoints_with_status_data)
            
            this.treatment_status_data.labels= Object.keys(this.front_data.treatment_with_status_data)
            this.treatment_status_data.datasets[0].data= Object.values(this.front_data.treatment_with_status_data)
        }
    }
}
</script>

<template>
    <div class="container-fluid">
        <div class="row align-items-stretch">
            <div class="col-md-8 h-100">
                <div class="container-fluid h-100 bg-primary bg-opacity-25 rounded-3 shadow-sm">
                    <!-- for bar charts -->
                    <div class="row my-4">
                        <!-- Appointment status counts -->
                        <div class="col-md-6">
                            <div v-if="appoints_status_data.labels">
                                <Bar :data="appoints_status_data" :options="options_for_appoints_status" />
                            </div>
                            <div v-else class="text-center">
                                <div class="spinner-border text-primary"></div>
                            </div>
                        </div>
                        <!-- Treatment status counts -->
                        <div class="col-md-6">
                            <div v-if="treatment_status_data.labels">
                                <Bar :data="treatment_status_data" :options="options_for_treatment_status" />
                            </div>
                             <div v-else class="text-center">
                                <div class="spinner-border text-primary"></div>
                            </div>
                        </div>
                    </div>
                    <!-- Doctor card data informations -->
                    <div class="row p-4 gap-2">
                        <!-- Rating and ranking -->
                        <div class="col card bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                            <div v-if="front_data" class="p-3">
                                <div class="d-flex gap-1">
                                    <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-star-fill"></i></span>
                                    <p class="m-2 fs-5"><span class="fw-semibold">Rating : </span> <span>{{ front_data.rating }}</span></p>
                                </div>
                                <p class="m-1 fs-5 fw-bold">Positions/Ranks:</p>
                                <p class="m-1 fs-5"><span class="fw-semibold">Overall: </span><span>{{front_data.doctor_overall_rank }}</span></p>
                                <p class="ms-1 fs-5"><span class="fw-semibold">By Department: </span><span>{{front_data.doctor_dept_rank }}</span></p>
                            </div>
                            <div v-else class="text-center">
                                <div class="spinner-border text-primar"></div>
                            </div>
                        </div>
                        <!-- # patiens have tried to interact -->
                        <div class="col card bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                            <div v-if="front_data" class="p-4">
                                <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-arrow-left-right"></i></span>
                                <p class="fs-5 my-3 fw-bold">{{ front_data.patients_tried_interact }}</p>
                                <p class="fs-5">Patients Tried To Interact With</p>
                            </div>
                            <div v-else class="text-center">
                                <div class="spinner-border text-primar"></div>
                            </div>
                        </div>
                        <!-- # patients have checked -->
                        <div class="col card bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                             <div v-if="front_data" class="p-4">
                                 <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-card-checklist"></i></span>
                                 <p class="my-3 fs-5 fw-bold">{{ front_data.checked_patients }}</p>
                                 <p class="fs-5">Checked Patients</p>
                             </div>
                             <div v-else class="text-center">
                                 <div class="spinner-border text-primar"></div>
                             </div>
                         </div>
                     </div>
                </div>
            </div>
            <!-- this is for doctor availability -->
            <div class="col-md-4 h-100">
                <div v-if="doctor_id" class="h-100">
                    <DoctorAvailability :doctor_id=doctor_id />
                </div>
                <div v-else class="text-center">
                    <div class="spinner-border text-primary"></div>
                </div>
            </div>
        </div>

        <!-- doctor upcoming appointments and assigned patients -->
        <div class="row mx-1 my-4">
            <div class="card bg-primary bg-opacity-25 rounded-4 shadow-sm">
                <div class="card-header">
                <ul class="nav nav-tabs card-header-tabs gap-1">
                    <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
                    <RouterLink :to="{name:'appoints'}" class="nav-link fw-semibold">Upcoming Appointments</RouterLink>
                    </li>
                    <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
                    <RouterLink :to="{name:'assign_patients'}" class="nav-link fw-semibold">Assign Patients</RouterLink>
                    </li>
                </ul>
                </div>
                <div class="card-body">
                    <div v-if="doctor">
                        <RouterView :doctor=doctor></RouterView>
                    </div>
                    <div v-else class="text-center">
                        <div class="spinner-border text-primary"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>










    
  <!-- <div class="doctor_page container">
      <section class="card doctor-card bg-success-border-subtle shadow-sm">
        <div v-if="loading" class="text-center my-4">
            <div class="spinner-border text-primary"></div>
        </div>

        <div v-else class="row text-start px-2 py-2">
            <div class="col-md-5 col-lg-4 d-flex flex-column gap-1 ps-5">
                <span><strong>Name :</strong>&nbsp; <span class="text-dark">{{doctor.name}}</span></span>
                <span><strong>Experience :</strong>
                    &nbsp;<span>{{doctor.experience}}
                    </span></span>
                <span><strong>Department :</strong>&nbsp;<span>{{doctor.department.dept_name}}</span></span>
                <span><strong>Specialization :</strong>&nbsp;<span>{{doctor.specialization}}</span></span>
                <span><strong>rating :</strong>&nbsp;<span>{{doctor.rating}}</span></span>
                <span style="width: 90%;"><strong>About Department
                        :</strong>&nbsp;<span>{{doctor.department.description}}</span></span>
            </div>
            <div class=" col-lg-8 d-flex align-items-center justify-content-center py-1">
                <img src=""
                    alt="doctor-photo" width="40%">
            </div>
            <div class="d-flex flex-column ps-5" style="width: 83%;">
                <span class="text-start"><strong>About Doctor
                        :</strong>&nbsp;<span>{{doctor.about}}</span></span>
            </div>
        </div>

      </section>

      <section class="row mt-5 mb-4 table-responsive-lg text-center">
          <div class="container position-relative">
              <div class="row">
                  <div class="col text-start ms-4">
                      <h4 class="">Upcoming Appointments:</h4>
                  </div>
                  <div class="col-md-5 col-lg-6 ms-4">
                      <form role="search" action="#">
                          <input class="form-control" id="doctorUpcomingAppoints" type="search" aria-label="Search"
                              placeholder="Eg. Patient name,Message,Appointment date or time etc">
                      </form>
                  </div>
              </div>
          </div>
          <table class="table text-center">
              <thead>
                  <tr>
                      <th scope="col">S.No</th>
                      <th scope="col">Patient Name</th>
                      <th scope="col">Patient Message</th>
                      <th scope="col">Patient History</th>
                      <th>Date</th>
                      <th>Time</th>
                      <th class="text-info" scope="col">Action1</th>
                      <th class="text-info" scope="col">Action2</th>
                      <th class="text-danger" scope="col">Action3</th>
                  </tr>
              </thead>
              <div v-if="loading" class="text-center my-4">
                <div class="spinner-border text-primary"></div>
              </div>
              <tbody v-else v-for="appoint in doctor.appointments" :key="appoint.id" class="table">
                  <tr>
                      <th scope="row">{{appoint.id}}</th>
                      <td>{{appoint.patient.name}}</td>
                      <td>{{appoint.patient_message}}</td>
                      <td><button @click="this.$router.push(`/patientHist/${appoint.patient_id}/doctor/${appoint.doctor_id}`)"
                                  class="btn btn-success">Check</button></td>
                      <td>{{appoint.appointment_date}}</td>
                      <td>{{appoint.appointment_s_time}}-{{appoint.appointment_e_time}}</td>

                      <td v-if="appoint.status==='unchecked'"><button @click="this.$router.push(`/doctor/patientDiagnosis/${appoint.id}`)" class="btn btn-success">Do
                                  Diagnosis</button>
                      </td>

                      <td v-else-if="appoint.status==='checked' && appoint.treatments[0].status===false"><a href=""><button
                                  class="btn btn-success">Update</button></a></td>

                      <td v-else class="text-Danger">None</td>



                      <td v-if="appoint.status==='checked' && appoint.treatments[0].status===false"><button onclick="" type="button"
                              class="btn btn-success bg-success">Mark as complete</button></td>
 
                      <td v-else-if="appoint.status==='checked' && appoint.treatments[0].status===true" class="text-info text-center">completed</td>

                      <td v-else class="text-info text-center">Do diagnosis first!!</td>



                      <td v-if="appoint.status!=='cancel'"><button onclick="" type="button"
                              class="btn btn-success bg-success">Concel</button></td>
                    
                      <td v-else class="text-danger text-center">Canceled</td>
                  </tr>
              </tbody>
          </table>
      </section>

  </div> -->

</template>
