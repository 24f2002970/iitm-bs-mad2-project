<script>
  import { useUserStore } from '@/stores/user';
  import axios from 'axios';
  import { mapStores } from 'pinia';


  export default {
    data(){
      return {
        patient:"",
        patientUpdateRequestBody:{
          username:"",
          password:"",
          email:"",
          user_id:"",
          name:"",
          age:"",
          blacklist:""
        }
      }
    },
    methods:{
      async getPatientInfo(id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/patient/${id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          this.patient= res.data || ""

        }catch(e){
          alert("Unable to fetch patient information,Try again!")
        }
      },

      async setPatientInfo(){
        try{

          const res= await axios.put(`http://127.0.0.1:5000/api/patient/${this.$route.params.patient_id}`, JSON.stringify(this.patientUpdateRequestBody), {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }  
          })

          alert("Patient is successfully updated!")
          // this.userStore.patient_id=this.$route.params.patient_id
          this.$router.go(-1)

        }catch(e){
          alert("Unable to update the patient!")
        }
      }
    },
    computed:{
      ...mapStores(useUserStore)
    },

    async mounted(){
      await this.getPatientInfo(this.$route.params.patient_id)

      if (this.patient){
        this.patientUpdateRequestBody.username= this.patient.user.username
        this.patientUpdateRequestBody.email= this.patient.user.email
        this.patientUpdateRequestBody.user_id= this.patient.user.id
        this.patientUpdateRequestBody.name= this.patient.name
        this.patientUpdateRequestBody.age= this.patient.age
        this.patientUpdateRequestBody.blacklist= this.patient.blacklist
      }
    }

  }

</script>

<template>
  <section class="container">
      <div class="row align-items-center justify-content-center">
          <div
              class="col-md-6 col-lg-4 bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow pt-2 px-4">
              <div class="d-flex align-items-center justify-content-center gap-3">
                  <div class="">
                      <img src="/logo.png" alt="log_img" width="43px" height="43px">
                  </div>
                  <div class="">
                      <h4>Edit Profile:</h4>
                  </div>
              </div>


              <form @submit.prevent="setPatientInfo">


                  <!-- patient main content -->
                  <div class="form-group d-flex gap-4 mt-3 ">
                      <span class="d-flex align-items-center ">Name <img src="/important_sign_asterisk.png"
                              alt="important_log" width="10px" height="10px"> </span>
                      <input v-model="patientUpdateRequestBody.name" class="form-control" type="text" placeholder="Eg: neha"
                          required style="width: 40vw;">
                  </div>
                  <div class=" form-group d-flex gap-5 mt-3 ">
                      <span class=" d-flex align-items-center pe-1">age</span>
                      <input v-model="patientUpdateRequestBody.age" class="form-control" type="text" placeholder="Eg: 18, 19"
                          style="width: 40vw;">
                  </div>
                  <div class="form-group d-flex mt-3">
                      <span class="d-flex align-items-center ">Username <img
                              src="/important_sign_asterisk.png" alt="important_log" width="10px"
                              height="10px"></span>
                      <input v-model="patientUpdateRequestBody.username" class="form-control" type="text" placeholder="Eg: neha@123"
                          required style="width: 40vw;">
                  </div>
                  <div class="form-group d-flex gap-1 mt-3">
                      <span class="d-flex align-items-center">Password <img
                              src="/important_sign_asterisk.png" alt="important_log" width="10px"
                              height="10px"></span>
                      <input v-model="patientUpdateRequestBody.password" class="form-control" type="password" required
                          style="width: 40vw;">
                  </div>

                  <div class="d-flex justify-content-between py-4">
                      <button @click="this.$router.go(-1)" type="button" class="btn btn-primary ">Back</button>
                      <button class="btn btn-primary" type="submit">Edit</button>

                  </div>

              </form>

          </div>
      </div>


  </section>
</template>

<style></style>