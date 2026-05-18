<script>
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';
import axios from 'axios';


  export default {
    data(){
      return {
        patients:[],
        searchTimeout:"",
        search:"",
        debounceSearch:"",
        loading:false,
        selectedCategory:"",
        ageRange:50,
        minCreatedDate:null,
        maxCreatedDate:null,
        debounceMinCreatedDate:null,
        debounceMaxCreatedDate:null,
        debounceAgeRange:"",
        csvFileNameToDownload:null,
        csvFileDownloadLoader:false
      }
    },

    computed:{
      ...mapStores(useUserStore),

      filterPatients(){
        const q= this.debounceSearch ? String(this.debounceSearch).trim().toLowerCase(): ""
        const minCreatedDate= this.debounceMinCreatedDate? new Date(this.debounceMinCreatedDate):""
        const maxCreatedDate= this.debounceMaxCreatedDate? new Date(this.debounceMaxCreatedDate):""


        return this.patients.filter((patient)=>{

          if (patient.blacklist){
            return false
          }

          if(this.debounceAgeRange && patient.age > this.debounceAgeRange){
            return false
          }
          
          if(minCreatedDate && maxCreatedDate){
            const patientCreatedDate= new Date(patient.created_at)
            if (patientCreatedDate< minCreatedDate){
              return false
            }
            if (patientCreatedDate>maxCreatedDate){
              return false
            }
          }
          if (minCreatedDate && !maxCreatedDate){
            const patientCreatedDate= new Date(patient.created_at)
            if (patientCreatedDate< minCreatedDate){
              return false
            }
          }
          if (!minCreatedDate && maxCreatedDate){
            const patientCreatedDate= new Date(patient.created_at)
            if (patientCreatedDate> maxCreatedDate){
              return false
            }
          }
          
          if (!q){
            return true
          }
          const name= String(patient.name ?? "").toLowerCase();
          return name.includes(q)
        })
      }

    },

    methods:{
      async getPatients(){
        try{
          const res= await axios.get("http://127.0.0.1:5000/api/patients", {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }            
          })
          this.patients= res?.data ?? []

        }catch(e){
          alert("Unable to fetch all the patients information!")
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

      onSearchInput(){
        clearTimeout(this.searchTimeout); //call this called debounce
        this.searchTimeout= setTimeout(() => {
          this.debounceSearch= this.search
        }, 500);
      },
      // for filter removing
      selectAll(){
        this.debounceSearch=""
        this.debounceAgeRange=""
        this.debounceMinCreatedDate=""
        this.debounceMaxCreatedDate=""
      },
      // for filtering
      applyFilter(){
        this.debounceAgeRange= this.ageRange
        this.debounceMinCreatedDate= this.minCreatedDate
        this.debounceMaxCreatedDate= this.maxCreatedDate
      },
      async getPatientDownloadInfo(){
        try{
          this.csvFileDownloadLoader=true
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/export_patients_csv`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          console.log(res)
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
          alert(`Something Went Wrong During Patients CSV File Download Process \n ${e}`)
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
          alert(`Something Went Wrong During Patients CSV File Downloading \n ${e}`)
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
          alert(`Something Went Wrong During Patients CSV File Downloading \n ${e}`)
        }
      }      
    }, 

    mounted(){
      this.getPatients()
    }
  }

</script>

<template>


  
  
  <section class="container-fluid">

    <div class="row mb-4">
      
      <div class="d-flex input-group">
        <span class="input-group-text bg-white"><i class="bi bi-search"></i></span>
        <div style="width: 50%;">
            <input v-model="search" @input="onSearchInput" id="registeredPatientInput" class="form-control" type="search" placeholder="Eg: Doctor id,name,experience,rating,dept etc" aria-label="Search">
        </div>
        <div class="dropdown ms-1">
          <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
            Filter
          </button>
          <form @submit.prevent="applyFilter" class="dropdown-menu p-4">
            <div class="mb-3">
              <button @click="selectAll" type="button">Select all</button>
            </div>
            <div class="mb-3">
              <label for="age_range">Age range</label>
              <input v-model.number="ageRange" type="range" min="0" max="150">
              <span>{{ ageRange }}</span>
            </div>
            <div class="mb-3">
              <label for="min_created_date" class="form-label">Min created date</label>
              <input v-model="minCreatedDate" type="date">
            </div>
            <div class="mb-3">
              <label for="max_created_date" class="form-label">Max created date</label>
              <input v-model="maxCreatedDate" type="date">
            </div>
            <input type="submit" ></input>
          </form>
        </div>
        <button @click="getPatientDownloadInfo" class="btn input-group-text bg-white">
          <span v-if="csvFileDownloadLoader===false"><i class="bi bi-download"></i></span>
          <div v-else class="text-center">
            <div class="spinner-border text-primary"></div>
          </div>
        </button>        
      </div>
    </div>


     
    <div id="adminPatientCard" class="row row-cols-3 row-cols-md-5">
      <div v-for="p in filterPatients" :key="p.id" class="card patient-card" style="max-width: 18rem;">
        <div class="card-body">
          <h5 class="card-title text-success fw-bold">{{ p.name }}</h5>

          <p class="card-text small mb-3 d-flex flex-column align-items-start">
              <span class="text-start"><strong>ID:</strong> {{ p.id }}</span>
              <span class="text-start"><strong>AGE:</strong> {{ p.age }} </span>
              <span class="text-start"><strong>JOINED DATE:</strong> {{ p.created_at }}</span>
              <span class="text-start"><strong>LAST UPDATE DATE:</strong> {{ p.updated_at }}</span>
          </p>
          <!-- Action links -->
          <div class="card-footer">
            <small>
              <button @click="this.$router.push(`/patientEditProfile/${p.id}`)" class="btn btn-success m-1" type="button"
                  value="edit">Edit</button>
              <button @click="deleteDoctPatAppoint('patient', p.id)" class="btn btn-success m-1"  type="button"
                value="delete">Delete</button>
              <button @click="addBlacklist('patient', p.id)" class="btn btn-success m-1" type="button"
                value="blacklist">Blacklist</button>
              <RouterLink :to="`/patientHist/${p.id}`" class="btn btn-success m-1">Patient History</RouterLink>
            </small>
          </div>
        </div>
      </div>
    </div>
  
  </section>
</template>

<style>

</style>