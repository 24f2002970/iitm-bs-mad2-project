<script>
  import axios from 'axios';
  import { useUserStore } from '@/stores/user';

  export default {
    data(){
      return {
        histAppoints:[]
      }
    },
    methods:{

      async patientDoctorHist(patient_id, doctor_id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/patient/${patient_id}/doctor/${doctor_id}/history`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          this.histAppoints= res && res.data ? res.data : []

        }catch(e){
          alert(`Not able to fetch appointments history between patient of id ${patient_id} and doctor of id ${doctor_id}`)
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
      }
    
    },

    computed:{
      userStore(){
        return useUserStore()
      }
    },
    mounted(){
      this.patientDoctorHist(this.$route.params.patient_id, this.$route.params.doctor_id)
    }
  }
</script>

<template>
  <section class="card patient-info container shadow-sm pt-3"
    style="height: auto;">
    <div class="ms-1 d-flex align-items-center gap-2">
      <div class="">
        <img src="/logo.png" alt="log_img" width="43px" height="43px">
      </div>
      <div class="">
        <h4>Patient History:</h4>
      </div>
    </div>

    <div class="row mt-4 ps-1">
      <div class="d-flex flex-column align-items-start gap-2">
        <span v-if="this.histAppoints[0]" class="fs-6"><strong>Patient Name :</strong> {{histAppoints[0].patient.name}}</span>
      </div>
    </div>

    <div class="row text-center px-1 my-4 table-responsive-lg">
      <table class=" table table-bordered">
        <thead class="table-primary">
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
          <tr v-for="appoint in histAppoints" class="">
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
.patient-info{
  background: rgba(255, 208, 194, 0.15);
}

</style>