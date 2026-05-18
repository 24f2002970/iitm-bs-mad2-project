<script>
  import axios from 'axios';
  import { useUserStore } from '@/stores/user';
  import { mapStores } from 'pinia';

  export default {
    data(){
      return {
        patient_info:"",
        csvFileNameToDownload:null,
        treatmentCSVLoader:false
      }
    },

    methods:{
      async getPatientHist(id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/patient/${id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          this.patient_info= res.data

        }catch(e){
          alert(`Not able to fetch patient id ${this.$route.params.patient_id} medical history`)
        }
      },
      checkAppointGetTreatment(appoint, criteria){
        if (appoint.treatments){
          const treat= appoint.treatments[0]? appoint.treatments[0] : null 
          const result= treat && treat[criteria] 
          return result? result: "None"
        }else{
          return "None"
        }
      },
      async getTreatmentDownloadInfo(){
        try{
          this.treatmentCSVLoader=true
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/export_treatments_csv/${this.patient_info.id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization": `Bearer ${this.userStore.token}`
            }
          })
          let task_id=null;
          if (res?.data){
            task_id= res.data.task_id
          }

          const statusInfo= async (task_id)=>{
            const task_status= await this.checkDownloadTaskInfo(task_id);
            if (task_status && task_status.status==="PENDING"){
              setTimeout(() => {
                statusInfo(task_id)
              }, 2000);
            }else{
              this.csvFileNameToDownload= task_status.result
              this.downloadTreatmentCSV(task_id)
            }
          }
          statusInfo(task_id)


        }catch(e){
          alert(`Something went wrong when tried to call Export Treatment CSV \n ${e}`)
        }finally{
          this.treatmentCSVLoader=false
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
          alert(`Something Went Wrong When Tried To Know Patients CSV File Downloading Status \n ${e}`)
        }
      },

      async downloadTreatmentCSV(task_id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/celery/download_csv/${task_id}`,{
            "responseType":"blob",
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          if (res?.data){
            // convert the response into a downlable url
            const url= window.URL.createObjectURL(new Blob([res?.data]))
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
    computed:{
      ...mapStores(useUserStore)
    },
    mounted(){
      this.getPatientHist(this.$route.params.patient_id)
    }
  }

</script>

<template>
  <section class="card patient-info container shadow-sm pt-3" style="height: auto;">
    <div class="ms-1 d-flex align-items-center gap-2">
      <div class="">
        <img src="/logo.png" alt="log_img" width="43px" height="43px">
      </div>
      <div class="">
        <h4>Patient History:</h4>
      </div>
      <button @click="getTreatmentDownloadInfo" class="btn p-2 bg-primary">
        <div v-if="treatmentCSVLoader" class="text-center">
          <div class="spinner-border text-primary"></div>
        </div>
        <span v-else><i class="bi bi-download"></i></span>
      </button> 
    </div>

    <div class="row mt-4 ps-1">
      <div class="d-flex flex-column align-items-start gap-2">
        <span class="fs-6"><strong>Patient Name :</strong> {{patient_info.name}}</span>
      </div>
    </div>

    <div class="row text-center px-1 my-4 table-responsive-lg">
      <table class=" table table-primary table-bordered">
        <thead>
          <tr>
            <th scope="col">Visit No.</th>
            <th scope="col">Doctor Name</th>
            <th scope="col">Department</th>
            <th scope="col">Visit Type</th>
            <th scope="col">Tests Done</th>
            <th scope="col">Diagnosis</th>
            <th scope="col">Prescription</th>
            <th scope="col">Visit Date</th>
            <th scope="col">Visit Time</th>
            <th class="text-info" scope="col">Medicines 101</th>
            <th class="text-info" scope="col">Medicines 011</th>
            <th class="text-info" scope="col">Medicines 100</th>
            <th class="text-info" scope="col">Medicines 001</th>
          </tr>
        </thead>
        <tbody class="table table-success">
          <tr v-for="appoint in patient_info.appointments" class="">
            <th scope="row">{{appoint.id}}</th>
            <td>{{appoint.doctor.name}}</td>
            <td>{{appoint.doctor.department.dept_name}}</td>
            <td>{{checkAppointGetTreatment(appoint, "visit_type")}}</td>
            <td>{{checkAppointGetTreatment(appoint, "test_done") }}</td>
            <td>{{checkAppointGetTreatment(appoint, "diagnosis")}}</td>
            <td>{{checkAppointGetTreatment(appoint, "prescription")}}</td>
            <td>{{checkAppointGetTreatment(appoint, "visit_date")}}</td>
            <td>{{checkAppointGetTreatment(appoint, "visit_time")}}</td>
            <td class="text-info">{{checkAppointGetTreatment(appoint, "med_101")}}</td>
            <td class="text-info">{{checkAppointGetTreatment(appoint, "med_011")}}</td>
            <td class="text-info">{{checkAppointGetTreatment(appoint, "med_100")}}</td>
            <td class="text-info">{{checkAppointGetTreatment(appoint, "med_001")}}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="mb-3 "><button @click="this.$router.go(-1)" class="btn  btn-primary" type="button">Back</button>
    </div>
  </section>
</template>


<style>

.patient-info {
  background: rgba(255, 208, 194, 0.15);
}

</style>

