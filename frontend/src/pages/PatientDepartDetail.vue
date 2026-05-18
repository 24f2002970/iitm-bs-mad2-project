<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { Button } from 'bootstrap';
import { mapStores } from 'pinia';

  export default {
    data(){
      return {
        departDoctors:null,
        doctSearch:null,
        doctorSearchSetTimeOut:null,
        debounceDoctSearch:null,
        doctExperRange:50,
        debounceDoctExperRange:null,
        doctRating:3.5,
        debounceDoctRating:null
      }
    },
    props:{
      dept_id:Number
    },
    emits:["dept-doctor-info"],
    methods:{
      async getDepartDoctors(){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/department/${this.dept_id}/doctors`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          this.departDoctors= res?.data ?? ""
        }catch(e){
          alert("Unable to fetch department doctors")
        }
      },
      putDeptDoctorId(id){
        this.$emit("dept-doctor-info", {"dept_doctor_id":id, "current_dept_id":this.dept_id})
      },
      closeSearchDept(){
        this.$emit("dept-doctor-info", {"dept_doctor_id":null, "current_dept_id":this.dept_id, "doctor_id_for_doctor_availability":null})
      },
      forCheckPatientSearchDoctorAvail(id){
        this.$emit("dept-doctor-info", {"doctor_id_for_doctor_availability":id, "current_dept_id":this.dept_id, "dept_doctor_id":null})
      },
      onDoctorSearchInput(){
        clearTimeout(this.doctorSearchSetTimeOut);
        this.doctorSearchSetTimeOut= setTimeout(() => {
          this.debounceDoctSearch= this.doctSearch
        }, 500);
      },
      putFilterToDebounceForDoctor(){
        this.debounceDoctExperRange= this.doctExperRange
        this.debounceDoctRating= this.doctRating
      },
      selectAllDoctors(){
        this.debounceDoctSearch= this.doctSearch= null
        this.debounceDoctExperRange= this.doctExperRange=null
        this.debounceDoctRating= this.doctRating= null
      },
    },
    computed:{
      ...mapStores(useUserStore),

      searchedDoctors(){
        const s= this.debounceDoctSearch? String(this.debounceDoctSearch).trim().toLowerCase():null
        const exper= this.debounceDoctExperRange? Number(this.debounceDoctExperRange):null 
        const rating= this.debounceDoctRating? Number(this.debounceDoctRating):null


        return this.departDoctors.doctors.filter((doctor)=>{
          if (exper && doctor.experience>exper){
            return false 
          }
          if (rating && doctor.rating> rating){
            return false
          }

          if (!s){
            return true 
          }
          const name= String(doctor.name).trim().toLowerCase()

          return name.includes(s)
        })
      }
    },

    mounted(){
      this.getDepartDoctors()
    }
  }
</script>
<template>


      
  <div v-if="dept_id" class="">
    <div class="d-flex input-group mb-2">
      <div><span class="input-group-text bg-white"><i class="bi bi-search"></i></span></div>
      <div style="width: 50%;">
          <input v-model="doctSearch" @input="onDoctorSearchInput" id="registeredPatientInput" class="form-control" type="search" placeholder="Search Doctor" aria-label="Search">
      </div>
      <div class="dropdown ms-1">
        <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
          Filter
        </button>
        <div class="dropdown-menu dropdown-menu-dark p-3">
          <form @submit.prevent="putFilterToDebounceForDoctor">
            <div class="mb-2 dropdown-item">
                <button @click="selectAllDoctors" type="button">Select all</button>
            </div>
            <div class="mb-2 dropdown-item">
                <label for="experience" class="form-label">Experience</label>
                <input v-model="doctExperRange" type="range" min="0" max="120" step="1">
                <span>{{ doctExperRange }}</span>
            </div>
            <div class="mb-2 dropdown-item">
                <label for="max_appoint_date" class="form-label">Rating</label>
                <input v-model="doctRating" type="range" min="0" max="5" step="0.1">
                <span>{{ doctRating }}</span>
            </div>
            <div class="dropdown-item"><input type="submit" ></input></div>
          </form>
        </div>
      </div>
      <div class="d-flex ms-2 align-items-center bg-light-subtle rounded-3">
          <button @click="closeSearchDept" class="btn p-0"><span class="fs-5"><i class="text-info ms-1 bi bi-x-circle"></i></span><span class="px-1 text-success">DETAILS</span></button>
      </div>
    </div>
    <div class="table-responsive-lg shadow-sm">
      <table class="table table-bordered text-center table-primary">
        <thead>
          <tr>
              <th>S.No</th>
              <th>Doctor Name</th>
              <th>Experience</th>
              <th>Rating</th>
              <th class="text-info">Action1</th>
              <th class="text-info">Action2</th>
          </tr>
        </thead>
        <tbody v-if="departDoctors" class="table table-success">
          <tr v-for="(doct, index) in searchedDoctors" :key="doct.id">
            <th scope="row">{{index+1}}</th>
            <td>{{doct.name}}</td>
            <td>{{doct.experience}}</td>
            <td>{{doct.rating}}</td>
            <td><button @click="forCheckPatientSearchDoctorAvail(doct.id)"  class="btn btn-success">Check Availability</button></td>
            <td><button @click="putDeptDoctorId(doct.id)" class="btn btn-success">View detail</button></td>

          </tr>
        </tbody>
        <div v-else class="text-center">
          <div class="spinner-border text-primary"></div>
        </div>
      </table>
    </div>

  </div>
  <div v-else class="text-center">
    <div class="spinner-border text-primary"></div>
  </div>



    




  <!-- <section class="row">
      <h5 class="text-center">Overview :</h5>
      <p class="text-center">{{departDoctors.description}}</p>
  </section>

  <section
      class="row card patient-card container my-2 py-3 table-responsive-lg bs-success-border-subtle shadow-sm"
      style="width: 100%; height: auto;">
      <div class="row position-relative mb-4">
          <div class="col-md-7 text-start ms-4">
              <h4>Doctors'list :</h4>
          </div>
          <div class="col position-relative end-0">
              <form class="d-flex ps-4" role="search">
                  <input id="doctorInfoInput" class="form-control me-2" type="search"
                      placeholder="Eg: S.no or Department name." aria-label="Search" />
              </form>
          </div>
      </div>
      <div class="row container text-center">
          <table class="ms-4 table">
              <thead>
                  <tr>
                      <td>S.No</td>
                      <td>Doctor Name</td>
                      <td>Experience</td>
                      <td>Rating</td>
                      <td class="text-info">Action1</td>
                      <td class="text-info">Action2</td>
                  </tr>
              </thead>
              <tbody id="doctorInfoTable" class="table table-hover">
                  <tr v-for="doct in departDoctors.doctors" :key="doct.id">
                      <th scope="row">{{doct.id}}</th>
                      <td>{{doct.name}}</td>
                      <td>{{doct.experience}}</td>
                      <td>{{doct.rating}}</td>
                      <td><RouterLink :to="`/patient/aboutDoctorAvailability/${doct.id}`" class="btn btn-success">Check
                                  Availability</RouterLink></td>
                      <td><button @click="this.$router.push(`/patient/aboutDepartDoctor/${doct.id}`)" class="btn btn-success">View
                                  detail</button></td>
                  </tr>
              </tbody>
          </table>
      </div>
  </section>
  <div>
     <button @click="this.$router.go(-1)" class="btn btn-success">Back</button>
  </div> -->

</template>