<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';

  export default {
    data(){
      return {
        doctors:[],
        departs:[],
        rating_range:3.5,
        exper_range:50,
        selectedDepart:"",
        searchTimeOut:"",
        search:"",
        debounceSearch:null,
        debounceRating_val:null,
        debounceExper_val:null,
        debounceSelectedDepart:null,
        csvFileNameToDownload:null,
        csvFileDownloadLoader:false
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

      async getDoctors(){

        try{
          const res= await axios.get("http://127.0.0.1:5000/api/doctors", {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          this.doctors= res?.data ?? []
        }catch(e){
          alert(`Unable to fetch doctors! \n ${e}`)
        }
      },

      doctorEdit(id){
        if (id){
          this.$router.push(`/addEditDoctor/${id}`)
        }else{
          this.$router.push(`/addEditDoctor`)
        }
      },

      async deleteDoctPatAppoint(obj, id){
        if (!confirm(`Are you sure you want to delete this ${obj} ?`)){
          return 
        }

        try{
          const res= await axios.delete(`http://127.0.0.1:5000/api/${obj}/${id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message= `${obj} of id ${id} Successfully deleted!`
          alert(message)
          location.reload()
        }catch(e){
          alert(`Not able to get ${obj} of id ${id}`)
        }
      },

      async addBlacklist(obj, id){
        if (!confirm(`Are you sure, you want to add this ${obj} in blacklist!`)){
          return
        }

        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/${obj}/${id}/blacklist`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          const message= res.data && res.data.message? res.data.message: `${obj} is Successfully added in blacklist!`
          
          alert(message)
          location.reload()

        }catch{
          alert(`Unable to add ${obj} in blacklist!`)
        }
      },

      onInputSearch(){
        clearTimeout(this.searchTimeOut) //for debouncing
        this.searchTimeOut= setTimeout(()=>{
          this.debounceSearch= this.search
        },500)
      },
      putFilterToDebounce(){
        this.debounceExper_val= this.exper_range
        this.debounceRating_val= this.rating_range
        this.debounceSelectedDepart= this.selectedDepart
      },
      selectAll(){
        this.debounceExper_val= this.exper_range=null
        this.debounceRating_val= this.rating_range = null
        this.debounceSelectedDepart= this.selectedDepart = null
      },

      async getDoctorDownloadInfo(){
        try{
          this.csvFileDownloadLoader=true
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/export_doctors_csv`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const task_id= res.data.task_id

          if (res?.data && res.data.status==="PENDING"){
            const statusInfo= async (task_id)=>{
              const result= await this.checkDownloadTaskInfo(task_id)

              if (result.status==="PENDING"){
                setTimeout(()=>statusInfo(task_id), 2000) //check after 2s
              }else{
                this.csvFileNameToDownload= result.result
                this.downloadDoctorCSV(task_id)
              }
            }
            statusInfo(task_id)

          }else{
            this.csvFileNameToDownload= result.result
            this.downloadDoctorCSV(task_id)
          }


        }catch(e){
          alert(`Something Went Wrong During Doctors CSV File Download Process \n ${e}`)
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
          alert(`Something Went Wrong During Doctors CSV File Downloading \n ${e}`)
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
          alert(`Something Went Wrong During Doctors CSV File Downloading \n ${e}`)
        }
      }

    },
    computed:{
      ...mapStores(useUserStore),

      getSearchedDoctors(){
        const q= this.debounceSearch? String(this.debounceSearch).trim().toLowerCase():null
        const rating_val= this.debounceRating_val? Number(this.debounceRating_val):null
        const exper_val= this.debounceExper_val?Number(this.debounceExper_val): null
        const dept= this.debounceSelectedDepart? this.debounceSelectedDepart: null

        // console.log(typeof exper_val);
        const searchedDoctors= this.doctors.filter((doctor)=>{
          if (doctor.blacklist){
            return false
          }

          if (rating_val && doctor.rating){
            if (Number(doctor.rating)> rating_val){
              return false
            }
          }
          if (exper_val && doctor.experience){
            const doct_exper= Number(doctor.experience)
            if(doct_exper> exper_val){
              return false
            }
          }
          if (dept && doctor.department?.dept_name){
            if(doctor.department.dept_name!==dept){
              return false
            }
          }

          if (!q){
            return true
          }

          const doct_name= String(doctor.name).trim().toLowerCase()
          const doct_special= String(doctor.specialization).trim().toLowerCase()
          const doct_dept= String(doctor.department.dept_name).trim().toLowerCase()
          const doct_about= String(doctor.about).trim().toLowerCase()

          return doct_name.includes(q)|| doct_special.includes(q)||doct_dept.includes(q)||doct_about.includes(q)
        })

        return searchedDoctors
      }


    },
    async mounted(){
      this.getDoctors()
      this.getAllDepartments()
    }
  }

</script>

<template>

  <div class="container-fluid">
    <div class="row mb-4">
      <div class="d-flex input-group">
        <span class="input-group-text bg-white"><i class="bi bi-search"></i></span>
        <div style="width: 50%;"><input v-model="search" @input="onInputSearch" id="registeredDoctorInput" class="form-control me-2" type="search" placeholder="Eg: Doctor name, Specialization name, About doctor" aria-label="Search"></div>

        <div class="dropdown ms-1">
          <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
            Filter
          </button>
          <form @submit.prevent="putFilterToDebounce" class="dropdown-menu p-4">
            <div class="mb-3">
              <button @click="selectAll" type="button">Select all</button>
            </div>
            <div class="mb-3">
              <label >Experience Range</label>
              <input v-model.number="exper_range" type="range" min="0" max="90">
              <span>{{ exper_range }}</span>
            </div>
            <div class="mb-3">
              <label for="">Rating</label>
              <input v-model.number="rating_range" type="range" min="0" max="5" step="0.1">
              <span>{{rating_range}}</span>
            </div>
            <div class="mb-3">
              <select v-model="selectedDepart" class="form-select" aria-label="Default select example" >
                <option disabled value="" >Departments</option>
                <option class="fw-semibold" value="" >Select all</option>
                <option v-for="depart in departs" :key="depart.id" :value="depart.dept_name" >{{ depart.dept_name }}</option>
              </select>
            </div>
            <input type="submit">
          </form>
        </div>
        <button @click="getDoctorDownloadInfo" class="btn input-group-text bg-white">
          <span v-if="csvFileDownloadLoader===false"><i class="bi bi-download"></i></span>
          <div v-else class="text-center">
            <div class="spinner-border text-primary"></div>
          </div>
        </button>
      </div>
    </div>

    <div class="row row-cols-3 row-cols-md-5">
      <div v-for="doct in getSearchedDoctors" :key="doct.id" class="doctor-card card mb-3" style="max-width: 18rem;">
        <img v-if="doct.photo_path" src="" alt="Doctor Photo" class="card-img-top">
        <p v-else>No photo uploaded yet.</p>
        <div class="card-body">
          <h5 class="card-title text-success fw-bold">{{ doct.name }}</h5>
          <h6 class="card-subtitle mb-3">{{ doct.specialization }}</h6>
          <div class="card-text d-flex flex-column text-start">
            <span class=""><strong>ID:</strong> {{ doct.id }}</span>
            <span class=""><strong>EXPERIENCE:</strong> {{ doct.experience }}</span>
            <span class=""><strong>Rating:</strong> {{ doct.rating }} </span>
            <span class=""><strong>Department:</strong> {{ doct.department.dept_name }}</span>
            <span class=""><strong>ABOUT:</strong> {{ doct.about }} </span>
          </div>

    <!-- action links -->
          <div class="card-footer">
            <small>
              <div class="d-flex justify-content-between gap-1 flex-wrap">
                <button @click="doctorEdit(doct.id)" class="btn btn-success" type="button"
                    value="edit">Edit</button>
                <button @click="deleteDoctPatAppoint('doctor', doct.id)" class="btn btn-success" type="button" 
                  value="delete">
                  Delete
                </button>
                <button @click="addBlacklist('doctor', doct.id)" class=" btn btn-success bg-success"
                  type="button" value="blacklist">Blacklist</button>
              </div>
            </small>
          </div>
        </div>
      </div>
    </div>
  </div>




</template>

<style>
  .doctor-card{
    background: rgba(255, 208, 194, 0.15);
  }
  .doctor-card:hover{
    transform: translateY(-1px);
    box-shadow: 0px 1px 4px rgba(0, 0, 0, 0.2);
  }
</style>