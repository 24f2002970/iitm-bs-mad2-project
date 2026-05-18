<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';
import PatientDepartDoctorDetail from './PatientDepartDoctorDetail.vue';
import PatientChooseDoctAvail from './PatientChooseDoctAvail.vue';

export default {
    components:{
        PatientDepartDoctorDetail,
        PatientChooseDoctAvail
    },
    data(){
        return {
            patient:null,
            patient_appoint_loading:false,
            departs:[],
            selectedDepart:"",
            debounceSelectedDepart:"",
            search:"",
            debounceSearch:"",
            settimeOut:"",
            searchDepartId:null,
            deptDoctorId:null,
            doctorIdForDoctorAvailablity:null,
            patientSearchUpcomingAppoint:null,
            debouncePatientSearchUpcomingAppoint:null,
            setTimeOutForUpcomingAppoint:null,
            filterUpcomingAppointByDept:null,
            DebounceUpcomingAppointByDept:null,
            filterUpcomingAppointByStartLimitDate:null,
            DebounceUpcomingAppointByStartLimitDate:null,
            filterUpcomingAppointByEndLimitDate:null,
            DebounceUpcomingAppointByEndLimitDate:null,
            filterUpcomingAppointByShift:null,
            DebounceUpcomingAppointByShift:null,
            upcomingAppointStatus:null,
            debounceUpcomingAppointStatus:null
        }
  },
  computed:{
    ...mapStores(useUserStore),
    searchedDepart(){
        const q= this.debounceSearch? String(this.debounceSearch).trim().toLowerCase():""
        
        return this.departs.filter((dept)=>{
            if(this.debounceSelectedDepart){
                if (dept.dept_name!== this.debounceSelectedDepart){
                    return false
                }
            }

            if(!q){
                return true 
            }
            const dept_name= dept.dept_name.trim().toLowerCase()
            return dept_name.includes(q)
        })
    },
    searchUpcomingAppoints(){
        const q= this.debouncePatientSearchUpcomingAppoint? String(this.debouncePatientSearchUpcomingAppoint).trim().toLowerCase() :null
        const dept= this.DebounceUpcomingAppointByDept? String(this.DebounceUpcomingAppointByDept).trim().toLowerCase() :null
        const startLimitDate= this.DebounceUpcomingAppointByStartLimitDate ? new Date(this.DebounceUpcomingAppointByStartLimitDate): null 
        const endLimitDate= this.DebounceUpcomingAppointByEndLimitDate ? new Date(this.DebounceUpcomingAppointByEndLimitDate): null 
        const shift= this.DebounceUpcomingAppointByShift? String(this.DebounceUpcomingAppointByShift).trim():null
        const status= this.debounceUpcomingAppointStatus ? String(this.debounceUpcomingAppointStatus).trim().toLowerCase():null
 

        return this.patient.appointments.filter((appoint)=>{
            const doctorDept= String(appoint.doctor.department.dept_name).trim().toLowerCase()
            const appointDate= new Date(appoint.appointment_date)
    

            if (status && appoint.status!==status){
                return false
            }

            if (dept && doctorDept!==dept){
                return false
            }
            if (startLimitDate && endLimitDate){
                if (appointDate < startLimitDate){
                    return false
                }
                if (appointDate > endLimitDate){
                    return false
                }
            }

            if (startLimitDate && !endLimitDate){
                if (appointDate < startLimitDate){
                    return false
                }
            }
            if (!startLimitDate && endLimitDate){
                if (appointDate > endLimitDate){
                    return false
                }
            }
            if (shift && appoint.doctor_shift!==shift){
                return false
            }

            if (!q){
                return true
            }

            const doctor_name= String(appoint.doctor.name).trim().toLowerCase()

            return doctor_name.includes(q) || doctorDept.includes(q)
        })
    }    
  },

  async created(){

    const user= this.userStore.user || null
    if (!user || !this.userStore.token) return this.$router.push("/login")

    await this.getId(user.id)
    if (this.userStore.patient_id){
        this.fetchMe()
    }
    
  },

  methods:{
    async getAllDepartments(){
    try{
        const res= await axios.get("http://127.0.0.1:5000/api/departments", {
        "headers":{
            "Content-Type":"application/json",
            "Access-Control-Allow-Origin":"*",
            "Authorization":`Bearer ${this.userStore.token}`
        }
        })
        this.departs= res?.data ?? []

    }catch(e){
        alert(`Unable to fetch department data! \n ${e}`)
    }
    },


    async getId(id){
        try{
            const res= await axios.get(`http://127.0.0.1:5000/api/user/${id}`, {
            "headers":{
                "Content-Type":"application/json",
                "Access-Control-Allow-Origin":"*",
                "Authorization":`Bearer ${this.userStore.token}`
            }
            })

            const role_id= res.data?.id ?? null
            this.userStore.patient_id = role_id
            this.userStore.setRoleId(role_id)



        }catch(e){
            alert(`Not getting any response from user resource api!\n, ${e}`)
        }finally{
            this.patient_appoint_loading=false
        }
    },

    async fetchMe(){
        this.patient_appoint_loading=true
        try{
            const res= await axios.get(`http://127.0.0.1:5000/api/patient/${this.userStore.patient_id}`, {
            "headers":{
                "Content-Type":"application/json",
                "Access-Control-Allow-Origin":"*",
                "Authorization":`Bearer ${this.userStore.token}`
            }
            })

            this.patient= res.data || null



        }catch(e){
            alert(`Not getting any response from user resource api!\n, ${e}`)
        }finally{
            this.patient_appoint_loading=false
        }
    },
    putFilterToDebounce(){
        this.debounceSelectedDepart= this.selectedDepart
    },

    inputSetTimeOut(){
        clearTimeout(this.settimeOut)
        this.settimeOut= setTimeout(() => {
            this.debounceSearch= this.search
        }, 500);
    },

    setCurrentSearchDeptId(id){
        this.$router.push({name:"patient_depart_detail"})
        this.searchDepartId= id
    },
    closeSearchDept(){
        this.searchDepartId=null
        this.deptDoctorId=null
        this.doctorIdForDoctorAvailablity= null
        this.$router.push("/patient_dashboard")
    },
    handleDeptDoctorId(deptDoctorInfo){
        
        this.searchDepartId= deptDoctorInfo['current_dept_id']
        this.deptDoctorId= deptDoctorInfo['dept_doctor_id']
        this.doctorIdForDoctorAvailablity= deptDoctorInfo['doctor_id_for_doctor_availability']

    },

    handleDoctorIdFromDoctorDetail(searchDetail){
        this.deptDoctorId=null
        this.doctorIdForDoctorAvailablity= searchDetail["doctor_id_for_check_avail"]
    },
    setTimeForUpcomingAppoints(){
        clearTimeout(this.setTimeOutForUpcomingAppoint);
        this.setTimeOutForUpcomingAppoint= setTimeout(() => {
            this.debouncePatientSearchUpcomingAppoint= this.patientSearchUpcomingAppoint
        }, 500);
    },
    filterFromUpcomingAppoints(){
        this.DebounceUpcomingAppointByDept= this.filterUpcomingAppointByDept
        this.DebounceUpcomingAppointByStartLimitDate= this.filterUpcomingAppointByStartLimitDate
        this.DebounceUpcomingAppointByEndLimitDate= this.filterUpcomingAppointByEndLimitDate
        this.DebounceUpcomingAppointByShift= this.filterUpcomingAppointByShift
        this.debounceUpcomingAppointStatus= this.upcomingAppointStatus
    },
    unfilterUpcomingAppoints(){
        this.DebounceUpcomingAppointByDept= this.filterUpcomingAppointByDept= null
        this.DebounceUpcomingAppointByStartLimitDate= this.filterUpcomingAppointByStartLimitDate =null
        this.DebounceUpcomingAppointByEndLimitDate= this.filterUpcomingAppointByEndLimitDate =null
        this.DebounceUpcomingAppointByShift= this.filterUpcomingAppointByShift= null
        this.debounceUpcomingAppointStatus=this.upcomingAppointStatus = null
    },

    async setAvailabilityForPatient(status, doct_ava_id, shift){
        try{
            let req_body={}
            if (shift==="first_shift"){
                req_body= {"first_shift":status}
            }else{
                req_body={"sec_shift":status}
            }
            const res= await axios.patch(`http://127.0.0.1:5000/api/availabilityById/${doct_ava_id}`, JSON.stringify(req_body), {
                "headers":{
                    "Content-Type":"application/json",
                    "Access-Control-Allow-Origin":"*",
                    "Authorization":`Bearer ${this.userStore.token}`
                }
            })
            
            return res?.data?.message

        }catch(e){
            alert(`Unable to update this appointment information in doctor availability! \n ${e}`)
        }
    },
    async cancelAppointment(id){
        try{
            const res= await axios.patch(`http://127.0.0.1:5000/api/appoint/${id}/cancel`,{}, {
                "headers":{
                    "Content-Type":"application/json",
                    "Access-Control-Allow-Origin":"*",
                    "Authorization":`Bearer ${this.userStore.token}`
                }
            })

            return res?.data
        }catch(e){
            alert(`Something went wrong during appointment cancelation! \n ${e}`)
        }
    },
    async askForDeleteAppoint(id, doctor_avail_id, shift){
        if (!confirm(`Do you want to delete an Appointment of id ${id}.`)) return

        const result= await this.cancelAppointment(id)

        if (result){
            const res1= await this.setAvailabilityForPatient("available", doctor_avail_id, shift)
            console.log(res1)
            if (res1){
                location.reload()
            }else{
                alert("Unable to update doctor availability!")
            }

        }
    },


  },

  mounted(){
    this.getAllDepartments()
  }

}

</script>

<template>
    <div class="container-fluid">
        <div class="row my-4 p-3 bg-primary bg-opacity-25 rounded-4 shadow-sm">
            <div class="col-md-4">
                <div class="d-flex input-group mb-2">
                    <div><span class="input-group-text bg-white"><i class="bi bi-search"></i></span></div>
                    <div style="width: 50%;">
                        <input v-model="search" @input="inputSetTimeOut" id="registeredPatientInput" class="form-control" type="search" placeholder="Search Department" aria-label="Search">
                    </div>
                    <div class="dropdown ms-1">
                        <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
                            Filter
                        </button>
                        <div class="dropdown-menu dropdown-menu-dark p-4">
                            <form @submit.prevent="putFilterToDebounce">
                                <select v-model="selectedDepart" class="form-select mb-2" aria-label="Default select example" >
                                    <option disabled value="" >Departments</option>
                                    <option class="fw-semibold" value="" >Select all</option>
                                    <option v-for="depart in departs" :key="depart.id" :value="depart.dept_name" >{{ depart.dept_name }}</option>
                                </select>
                                <input type="submit">
                            </form>
                        </div>
                    </div>
                    <div class="d-flex align-items-center ms-2 bg-light-subtle rounded-3">
                        <button @click="closeSearchDept" class="btn p-0"><span class="fs-5"><i class="text-info ms-1 bi bi-x-circle"></i></span><span class="px-1 text-success">SEARCH DEPT</span></button>
                    </div>
                </div>
                <div class="table-responsive-lg shadow-sm">
                    <table class="table table-bordered text-center">
                        <tbody class="table-success ">
                            <tr v-for="dept in searchedDepart" :key="dept.id">
                                <th scope="row">{{ dept.id }}</th>
                                <td class="">{{ dept.dept_name }}</td>
                                <td class="text-end"><button @click="setCurrentSearchDeptId(dept.id)" class="btn btn-success">View details</button></td>
                            </tr>
                        </tbody>
                    </table>
                </div>

            </div>
            <div class="col-md-4">
                <div v-if="searchDepartId">
                    <RouterView :dept_id= searchDepartId :key="searchDepartId" @dept-doctor-info="handleDeptDoctorId" />
                </div>
                <div v-else class="text-center bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                    <span>PLACE FOR SEARCHED DEPARTMENT!</span>
                </div>
            </div>
            <div class="col-md-4">
                <div v-if="deptDoctorId">
                    <PatientDepartDoctorDetail :dept_doctor_id= deptDoctorId :key="deptDoctorId" @search-detail="handleDoctorIdFromDoctorDetail" />
                </div>
                <div v-else-if="doctorIdForDoctorAvailablity">
                    <PatientChooseDoctAvail :doctor_id="doctorIdForDoctorAvailablity" :key="doctorIdForDoctorAvailablity" />
                </div>
                <div v-else class="text-center bg-secondary bg-opacity-25 rounded-3 shadow-sm">
                    <span>PLACE FOR SEARCHED DOCTOR DETAILS!</span>
                </div>
            </div>
        </div>

        <!-- For patient upcoming appointments -->
        <div class="row">
            <div class="card bg-primary bg-opacity-25 rounded-4 shadow-sm text-center">
                <div class="card-header">
                    <ul class="nav nav-tabs card-header-tabs">
                        <li class="nav-item">
                            <a class="nav-link disabled" aria-current="true" href="#">Upcoming Appointments</a>
                        </li>
                    </ul>
                </div>
                <div class="card-body">
                    <div class="d-flex mb-2 input-group">
                        <div><span class="input-group-text bg-white"><i class="bi bi-search"></i></span></div>
                        <div style="width: 50%;"><input v-model="patientSearchUpcomingAppoint" @input="setTimeForUpcomingAppoints" class="form-control" type="search" placeholder="Eg: Doctor id,name,experience,rating,dept etc" aria-label="Search"></div>
                        <div class="dropdown ms-1">
                        <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
                            Filter
                        </button>
                        <div class="dropdown-menu dropdown-menu-dark p-4">
                            <form @submit.prevent="filterFromUpcomingAppoints">
                                <div class="dropdown-item"><button @click="unfilterUpcomingAppoints">Select all</button></div>
                                <div class="dropdown-item mb-3">
                                    <select v-model="filterUpcomingAppointByDept" class="form-select" aria-label="Default select example">
                                        <option disabled value="null" >DEPARTMENTS</option>
                                        <option value="">Select all</option>
                                        <option v-for="depart in departs" :value="depart.dept_name">{{ depart.dept_name }}</option>
                                    </select>
                                </div>
                                <div class="dropdown-item mb-3">
                                    <label for="">Appointment date range : </label>
                                    <input v-model="filterUpcomingAppointByStartLimitDate" type="date">
                                    <span> to </span>
                                    <input v-model="filterUpcomingAppointByEndLimitDate" type="date">
                                </div>
                                <div class="dropdown-item mb-3">
                                    <select v-model="filterUpcomingAppointByShift">
                                        <option disabled value="null">SHIFT</option>
                                        <option value="">All</option>
                                        <option value="first_shift">First shift (08:00-12:00)</option>
                                        <option value="sec_shift">Second shift (16:00-21:00)</option>
                                    </select>
                                </div>
                                <div class="dropdown-item mb-3">
                                    <select v-model="upcomingAppointStatus">
                                        <option disabled value="null">STATUS</option>
                                        <option value="">All</option>
                                        <option value="checked">Checked</option>
                                        <option value="unchecked">Unchecked</option>
                                        <option value="cancel">Cancel</option>
                                    </select>
                                </div>
                                <div class="dropdown-item"><input type="submit"></div>
                            </form>
                        </div>
                        </div>       
                    </div>
                    <table class="table table-bordered">
                        <thead class="table-primary">
                            <tr>
                                <th class="text-center" scope="col">S.No</th>
                                <th class="text-center" scope="col">Doctor name</th>
                                <th class="text-center" scope="col">Department</th>
                                <th class="text-center" scope="col">Date</th>
                                <th class="text-center">Time</th>
                                <th class="text-info text-center" scope="col">Check Diagnosis</th>
                                <th class="text-danger text-center" scope="col">Action</th>
                            </tr>
                        </thead>
                        <tbody class="table-success">
                            <div v-if="patient_appoint_loading" class="text-center my-4">
                                <div class="spinner-border text-primary"></div>
                            </div>

                
                            <tr v-else v-if="patient" v-for="(appoint,index) in searchUpcomingAppoints" :key="appoint.id">
                                <td>{{index+1}}</td>
                                <td>{{appoint.doctor.name}}</td>
                                <td>{{appoint.doctor.department.dept_name}}</td>
                                <td>{{appoint.appointment_date}}</td>
                                <td>{{appoint.appointment_s_time}}-{{appoint.appointment_e_time}}</td>

                                <td v-if="appoint.status==='checked' && appoint.treatments[0].status===true"><button @click="this.$router.push(`/patientHist/${appoint.patient_id}/doctor/${appoint.doctor_id}`)" class="btn btn-success">Completed</button></td>
                                <td v-else-if="appoint.status==='cancel'" class="text-danger">Rejected</td>
                                <td v-else class="text-success">Pending</td>
                            
                    
                                <td v-if="appoint.status==='unchecked'"><button @click="askForDeleteAppoint(appoint.id, appoint.doctor_avail_id, appoint.doctor_shift)"
                                        class="btn btn-success bg-success">Cancel</button></td>
                                <td v-else class="text-danger">None</td>
                            </tr>
                        </tbody>
                    </table>
                
                </div>
            </div>
        </div>
    </div>






  <!-- <div class="text-center">
      <section class="card patient-card container my-5 py-3 table-responsive-lg bg-success-border-subtle shadow-sm"
          style="width: 100%; height: auto;">
          <div class="row position-relative mb-4">
              <div class="col-md-7 text-start ms-4">
                  <h4>Departments:</h4>
              </div>
              <div class="col position-relative end-0">
        
                    <input v-model="search" @input="inputSetTimeOut" class="form-control me-2" type="search" placeholder="Eg: Department name."
                        id="departmentSearchInput" aria-label="Search" />
                    <div class="dropdown">
                        <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
                            Filter
                        </button>
                        <form @submit.prevent="putFilterToDebounce" class="dropdown-menu p-4">
                            <select v-model="selectedDepart" class="form-select" aria-label="Default select example" >
                                <option disabled value="" >Departments</option>
                                <option class="fw-semibold" value="" >Select all</option>
                                <option v-for="depart in departs" :key="depart.id" :value="depart.dept_name" >{{ depart.dept_name }}</option>
                            </select>
                            <input type="submit">
                        </form>
                    </div>
          
              </div>
          </div>
          <div class="row container text-center">
              <table class="ms-4 table" id="departmentTable">
                  <tbody class="table table-hover" id="departmentTableBody">
                      <tr v-for="dept in searchedDepart" :key="dept.id">
                          <th scope="row">{{ dept.id }}</th>
                          <td class="">{{ dept.dept_name }}</td>
                          <td class="text-end"><button @click="this.$router.push(`/patient/aboutDepartment/${dept.id}`)"
                                      class="btn btn-success">View
                                      details</button>
                          </td>
                      </tr>
                  </tbody>
              </table>
          </div>
      </section>

      <section class="container my-5 table-responsive-lg">
          <div class="row  position-relative mb-4">
              <div class="col-md-4 col-lg-6 text-start ps-5">
                  <h4>Top Upcoming Appointments:</h4>
              </div>
              <div class="col-md-8 col-lg-6 position-relative end-0">
                  <form class="d-flex ps-4" role="search">
                      <input class="form-control me-2" type="search" id="appointmentSearchInput"
                          placeholder="Eg: Doctor name, department, date etc. " aria-label="Search" />
                  </form>
              </div>
          </div>

      
          <table class="ms-4 table" id="appointmentTable">

              <thead>
                  <tr>
                      <th class="text-center" scope="col">S.No</th>
                      <th class="text-center" scope="col">Doctor name</th>
                      <th class="text-center" scope="col">Department</th>
                      <th class="text-center" scope="col">Date</th>
                      <th class="text-center">Time</th>
                      <th class="text-info text-center" scope="col">Check Diagnosis</th>
                      <th class="text-danger text-center" scope="col">Action</th>
                  </tr>
              </thead>
              <tbody id="appointmentTableBody">
                <div v-if="patient_appoint_loading" class="text-center my-4">
                    <div class="spinner-border text-primary"></div>
                </div>

    
                <tr v-else v-if="patient" v-for="appoint in patient.appointments" :key="appoint.id">
                    <td>{{appoint.id}}</td>
                    <td>{{appoint.doctor.name}}</td>
                    <td>{{appoint.doctor.department.dept_name}}</td>
                    <td>{{appoint.appointment_date}}</td>
                    <td>{{appoint.appointment_s_time}}-{{appoint.appointment_e_time}}</td>

                    <td v-if="appoint.status==='checked' && appoint.treatments[0].status===true"><a href=""><button class="btn btn-success">Completed</button></a></td>
                    <td v-else-if="appoint.status==='cancel'" class="text-danger">Rejected</td>
                    <td v-else class="text-success">Pending</td>
                
        
                    <td v-if="appoint.status==='unchecked'"><button onclick=""
                            class="btn btn-success bg-success">Cancel</button></td>
                    <td v-else class="text-danger">None</td>
        
                </tr>

              </tbody>
          </table>
      </section>

  </div> -->
</template>
