<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';
  export default {
    data(){
      return {
        appoints:[],
        departments:[],
        selectedDepart:"",
        startLimitAppointDate:"",
        endLimitAppointDate:"",
        search:"",
        timingShift:"",
        appointStatus:"",
        debounceSearch:"",
        debounceSelectedDepart:"",
        debounceStartLimitAppointDate:"",
        debounceEndLimitAppointDate:"",
        debounceAppointStatus:"",
        debounceTimingShift:"",
        setTimeOut:"",
        csvFileNameToDownload:null,
        csvFileDownloadLoader:false

      }
    },
    methods:{
      async deleteAppoint(id){
        if (!confirm(`Are you sure you want to delete this appointment ?`)){
          return 
        }

        try{
          const res= await axios.delete(`http://127.0.0.1:5000/api/appoint/${id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message= `Appointment of id ${id} Successfully deleted!`
          alert(message)
          location.reload()
        }catch(e){
          alert(`Not able to get appointment of id ${id}`)
        }
      },

      async getAppoints(){
        try{
          const res= await axios.get("http://127.0.0.1:5000/api/appointments", {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          this.appoints= res?.data ?? []
        }catch(e){
          alert(`Unable to fetch all appointments! \n ${e}`)
        }
      },

      async getAllDepartments(){
        try{
          const res= await axios.get("http://127.0.0.1:5000/api/departments", {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          this.departments= res?.data ?? []

        }catch(e){
          alert(`Unable to fetch department data! \n ${e}`)
        }
      },

      fromFilterToDebounce(){
        this.debounceSelectedDepart= this.selectedDepart
        this.debounceStartLimitAppointDate= this.startLimitAppointDate
        this.debounceEndLimitAppointDate= this.endLimitAppointDate
        this.debounceTimingShift= this.timingShift
        this.debounceAppointStatus= this.appointStatus
      },
      inputSetTimeOut(){
        clearTimeout(this.setTimeOut)
        this.setTimeOut= setTimeout(() => {
          this.debounceSearch= this.search
        }, 500);
      },
      selectAll(){
        this.debounceSelectedDepart= this.selectedDepart=""
        this.debounceStartLimitAppointDate= this.startLimitAppointDate=""
        this.debounceEndLimitAppointDate= this.endLimitAppointDate=""
        this.debounceTimingShift= this.timingShift=""
        this.debounceAppointStatus= this.appointStatus  =""
      },

      async getAppointsDownloadInfo(){
        try{
          this.csvFileDownloadLoader=true
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/export_appointments_csv`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          console.log(res.data)
          const task_id= res.data.task_id

          if (res?.data && res.data.status==="PENDING"){
            const statusInfo= async (task_id)=>{
              const result= await this.checkDownloadTaskInfo(task_id)
              console.log(result)

              if (result.status==="PENDING"){
                setTimeout(()=>statusInfo(task_id), 2000) //check after 2s
              }else{
                this.csvFileNameToDownload= result.result
                this.downloadDoctorCSV(task_id)
              }
            }
            statusInfo(task_id)

          }else{
            console.log(result)
            this.csvFileNameToDownload= result.result
            this.downloadDoctorCSV(task_id)
          }


        }catch(e){
          alert(`Something Went Wrong During Appointments CSV File Download Process \n ${e}`)
        }finally{
          this.csvFileDownloadLoader=false
        }
      },
      async checkDownloadTaskInfo(task_id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/task_status/${task_id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            } 
          })
          if (res?.data){
            return res.data
          }
        }catch(e){
          alert(`Something Went Wrong During Appointments CSV File Downloading \n ${e}`)
        }
      },

      async downloadDoctorCSV(task_id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/download_csv/${task_id}`, {
            responseType:"blob",
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            } 
          })
          if (res?.data){
            // convert response into a downloadable url
            const url= window.URL.createObjectURL(new Blob([res.data]))
            // now a browser link , which is tempropary is created

            // create a hidden download link
            const link= document.createElement("a")
            // so it will create <a> in memory
            
            // set the url in this <a>
            link.href= url 
            
            // set file name
            link.setAttribute("download", this.csvFileNameToDownload)
            // so this will tell, which click this link download this file

            // now add the link on the page 
            document.body.appendChild(link)
            // Trigger the download
            link.click()
            // remove the link
            link.remove()
            // free memory
            URL.revokeObjectURL(url)
          }

        }catch(e){
          alert(`Something Went Wrong During Appointments CSV File Downloading \n ${e}`)
        }
      }


    },
    computed:{
      ...mapStores(useUserStore),

      getSelectedAppoints(){
        const q= this.debounceSearch? String(this.debounceSearch).trim().toLowerCase():""
        
        return this.appoints.filter((appoint)=>{
          if (this.debounceSelectedDepart && appoint.doctor.department.dept_name){
            if (appoint.doctor.department.dept_name!==this.debounceSelectedDepart){
              return false
            }
          }
          if (this.debounceStartLimitAppointDate && this.debounceEndLimitAppointDate){
            const startLimitAppoint= new Date(this.debounceStartLimitAppointDate)
            const endLimitAppoint=new Date(this.debounceEndLimitAppointDate)
            const appoint_date=new Date(appoint.appointment_date)


            if (appoint_date <startLimitAppoint){
              return false
            }
            if (appoint_date>endLimitAppoint){
              return false
            }
          }
          if (this.debounceStartLimitAppointDate){
            const startLimitAppoint= Date(this.debounceStartLimitAppointDate)
            const appoint_date= Date(appoint.appointment_date)
            if (appoint_date <startLimitAppoint){
              return false
            }
          }

          if(this.debounceEndLimitAppointDate){
            const endLimitAppoint= Date(this.debounceEndLimitAppointDate)
            const appoint_date= Date(appoint.appointment_date)
            if (appoint_date>endLimitAppoint){
              return false
            }
          }

          if (this.debounceTimingShift){
            const timingShift= String(this.debounceTimingShift)
            const startLimit= Date("12:00")
            const endLimit= Date("16:00")

            if (timingShift==="first" && appoint.appointment_e_time>startLimit){
              return false
            }
            if (timingShift==="second" && appoint.appointment_s_time<endLimit){
              return false
            }
          }

          if (this.debounceAppointStatus){
            if (appoint.status!==this.debounceAppointStatus){
              return false
            }
          }

          if (!q){
            return true
          }
          const doctor_name= String(appoint.doctor.name).trim().toLowerCase()
          const patient_name= String(appoint.patient.name).trim().toLowerCase()

          return doctor_name.includes(q) || patient_name.includes(q)

        })
      },

    },
    mounted(){
      this.getAppoints()
      this.getAllDepartments()
    }
  }

</script>



<template>
  
  <div class="container-fluid">
    <div class="row mb-2">
      <div class="d-flex input-group">
        <span class="input-group-text bg-white"><i class="bi bi-search"></i></span>
        <div style="width: 50%;"><input v-model="search" @input="inputSetTimeOut" class="form-control" type="search" placeholder="Eg: Doctor id,name,experience,rating,dept etc" aria-label="Search"></div>
        <div class="dropdown ms-1">
          <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
            Filter
          </button>
          <form @submit.prevent="fromFilterToDebounce" class="dropdown-menu p-4">
            <button @click="selectAll">Select all</button>
            <div class="mb-3">
              <select v-model="selectedDepart" class="form-select" aria-label="Default select example">
                <option disabled value="">Departments</option>
                <option value="">Select all</option>
                <option v-for="depart in departments" :value="depart.dept_name">{{ depart.dept_name }}</option>
              </select>
            </div>
            <div class="mb-3">
              <label for="">Appointment date range</label>
              <input v-model="startLimitAppointDate" type="date">
              <span>to</span>
              <input v-model="endLimitAppointDate" type="date">
            </div>
            <div class="mb-3">
              <select v-model="timingShift">
                <option disabled value="">Shift</option>
                <option value="">All</option>
                <option value="first">First shift (08:00-12:00)</option>
                <option value="second">Second shift (16:00-21:00)</option>
              </select>
            </div>
            <div class="mb-3">
              <select v-model="appointStatus">
                <option disabled value="">Status</option>
                <option value="">All</option>
                <option value="checked">Checked</option>
                <option value="unchecked">Unchecked</option>
                <option value="cancel">Cancel</option>
              </select>
            </div>
            <input type="submit">
          </form>
        </div>
        <button @click="getAppointsDownloadInfo" class="btn input-group-text bg-white">
          <span v-if="csvFileDownloadLoader===false"><i class="bi bi-download"></i></span>
          <div v-else class="text-center">
            <div class="spinner-border text-primary"></div>
          </div>
        </button>        
      </div>
    </div>
    <!-- col-md-5 col-lg-6 -->
    <div class="row">
      <section class="table-responsive-lg">
        <table class="table table-primary table-bordered text-center">
          <thead>
            <tr>
                <th scope="col">Id</th>
                <th scope="col">Patient Name</th>
                <th scope="col">Doctor Name</th>
                <th scope="col">Department</th>
                <th scope="col">appointment Date</th>
                <th scope="col">Timing</th>
                <th scope="col">Health issue</th>
                <th scope="col">Patient History</th>
                <th class="text-info" scope="col">Status</th>
                <th class="text-danger" scope="col">Action</th>
            </tr>
          </thead>
          <tbody id="appointmentTable" class="table-info">
            <tr v-for="a in getSelectedAppoints" :key="a.id">
              <th scope="row">{{a.id}}</th>
              <td>{{a.patient.name}}</td>
              <td>{{a.doctor.name}}</td>
              <td>{{a.doctor.department.dept_name}}</td>
              <td>{{a.appointment_date}}</td>
              <td>{{a.appointment_s_time}} - {{a.appointment_e_time}}</td>
              <td>{{a.patient_message}}</td>
              <td class="table-active"><button @click="this.$router.push(`/patientHist/${a.patient.id}/doctor/${a.doctor.id}`)" class="btn btn-success"
                          type="button">Patient History</button></td>
              <td class="text-success">{{ a.status}}</td>
              <td class="table-active"><button class="btn btn-success bg-success" type="button"
                     @click="deleteAppoint( a.doctor.id)">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
      </section>
    </div>
  </div>


</template>

