<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';
  export default {
    data(){
      return {
        appoint:"",
        updateStatus:false,
        treat_id:null,
        req_body:{
          appointment_id:this.$route.params.appoint_id,
          visit_date:"",
          visit_time:"",
          visit_type:"",
          test_done:"",
          diagnosis:"",
          prescription:"",
          status:false,
          med_100:"",
          med_001:"",
          med_101:"",
          med_011:""
        }
      }
    },
    methods:{
      async getAppoint(){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/appoint/${this.$route.params.appoint_id}`, {
            "headers":{
              "Content-Type":"application/json", 
              "Access-Control-Allow-Origin":"*", 
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          this.appoint= res?.data ?? null

          if (res?.data){
            const appoint= res.data
            const treatment= appoint?.treatments
            
            if (treatment.length!==0){
              this.updateStatus=true
              this.treat_id= treatment[0].id
          

              this.req_body.visit_type= treatment[0].visit_type
              this.req_body.test_done= treatment[0].test_done
              this.req_body.diagnosis= treatment[0].diagnosis
              this.req_body.test_done= treatment[0].test_done
              this.req_body.prescription= treatment[0].prescription
              this.req_body.status=treatment[0].status
              this.req_body.med_100= treatment[0].med_100
              this.req_body.med_001= treatment[0].med_001
              this.req_body.med_101= treatment[0].med_101
              this.req_body.med_011= treatment[0].med_011
            }
          }


        }catch(e){
          alert(`Unable to get treatment information! \n ${e}`)
        }
      },
      async createTreat(){
        try{
          const res= await axios.post(`http://127.0.0.1:5000/api/createTreatment`, JSON.stringify(this.req_body) ,{
            "headers":{
              "Content-Type":"application/json", 
              "Access-Control-Allow-Origin":"*", 
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message = res?.data?.message ?? null
          // alert(message)
          return message
        }catch(e){
          alert(`Unable to create a treatment! \n ${e}`)
        }
      },
      async updateTreat(id){
        try{
          const res= await axios.patch(`http://127.0.0.1:5000/api/treatment/${id}`, JSON.stringify(this.req_body) ,{
            "headers":{
              "Content-Type":"application/json", 
              "Access-Control-Allow-Origin":"*", 
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message = res?.data?.message ?? null
          // alert(message)
          return message
        }catch(e){
          alert(`Unable to update a treatment! \n ${e}`)
        }
      },
      async appointStatusUpdate(){
        try{
          const res= await axios.patch(`http://127.0.0.1:5000/api/appoint/${this.appoint.id}/checked`, JSON.stringify(this.req_body) ,{
            "headers":{
              "Content-Type":"application/json", 
              "Access-Control-Allow-Origin":"*", 
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message = res?.data?.message ?? null
          // alert(message)
          return message
        }catch(e){
          alert(`Unable to change status of appointment as checked! \n ${e}`)
        }
      },
      async doctAvailUpdate(){
        try{
          let ava_req_body={}
          if (this.appoint?.doctor_shift==="first_shift"){
            ava_req_body['first_shift']="booked"
          }else{
            ava_req_body["sec_shift"]= "booked"
          }
          const res= await axios.patch(`http://127.0.0.1:5000/api/availabilityById/${this.appoint.doctor_avail_id}`, JSON.stringify(ava_req_body) ,{
            "headers":{
              "Content-Type":"application/json", 
              "Access-Control-Allow-Origin":"*", 
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const message = res?.data?.message ?? null
          // alert(message)
          return message
        }catch(e){
          alert(`Unable to change curresponding doctor availability as a booked! \n ${e}`)
        }
      },

      async seqRun(){
        const res1= await this.createTreat()
        if (res1){
          const res2= await this.appointStatusUpdate()
          const res3= await this.doctAvailUpdate()
          console.log(res2, res3)
          if (res2 && res3){
            alert("Now you have selected that appointment to check!. Next step to complete treatment and confirm")
          }
          location.reload()
          this.$router.go(-1)
          
        }


      }
    }, 
    computed:{
      ...mapStores(useUserStore)
    },
    async mounted(){
      await this.getAppoint()
      if (this.appoint){
        this.req_body.visit_date= this.appoint.appointment_date
        this.req_body.visit_time= this.appoint.appointment_s_time
      }
    }

  }

</script>

<template>
  <section
      class="add-doctor container bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow pt-2 px-4">
      <div class="row">
          <div class="col-1 img-cover d-flex justify-content-center">
              <img src="/logo.png" alt="log_img" width="43px" height="43px">
          </div>
          <div class="col-11 d-flex align-items-center">
              <h4>Patient Diagnosis:</h4>
          </div>
      </div>

      <div class="row">
          <div class="col-6 d-flex flex-column ms-5 mt-3">
              <span><strong>Patient Name :</strong>&nbsp;{{appoint?.patient?.name}}</span>
              <span><strong>Patient Message :</strong>&nbsp;{{appoint?.patient_message}}</span>
          </div>
      </div>

      <div class="row diagnosis-card mt-3">
          <div class="col-md-10 col-lg-12">
            <form v-if="updateStatus && treat_id" @submit.prevent="updateTreat(treat_id)" class="add-doctor-form">
                  <div class="d-flex flex-column align-items-start">
                      <!-- diagnosis main content -->
                      <div class="form-group d-flex justify-content-start gap-1 mt-2 ms-5">
                          <span class="d-flex align-items-center">Visit Date<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_log" width="10px" height="10px"></span>
                          <input class="form-control" type="date" v-model="req_body.visit_date"
                              style="width: 40vw;" required>
                      </div>


                      <div class="form-group d-flex justify-content-start mt-2 ms-5">
                          <span class="d-flex align-items-center pe-1">Visit Time<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_log" width="10px" height="10px"></span>
                          <input class="form-control" type="time" v-model="req_body.visit_time"
                              style="width: 40vw;">
                      </div>

                      <div class="form-group d-flex justify-content-start gap-1 mt-2 ms-5">
                          <label class="d-flex align-items-center">Visit Type<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_logo" height=" 10px"></label>
                          <input class="form-control" type="text" v-model="req_body.visit_type"
                              placeholder="Eg: In person, online" style="width: 40vw;" required>
                      </div>


                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Test Done <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.test_done"
                              placeholder="Eg: ECG(Electrocardiogram), BP(Blood Pressures) etc"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Diagnosis <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.diagnosis"
                              placeholder="Eg: Type 2 Diabetes, Hypertension, Common Cold etc"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Prescription <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" 
                              placeholder="Eg: Follow a low-sugar diet, walk 30 min daily, Do execercise etc" v-model="req_body.prescription"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine100</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_100"
                              placeholder="Medicines which have to take at the morning time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine001</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_001"
                              placeholder="Medicines which have to take at the night time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine101</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_101"
                              placeholder="Medicines which have to take at the morning and the night time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine011</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_011"
                              placeholder="Medicines which have to take at the evening and the night time."></textarea>
                      </div>

                  </div>
                  <div class="d-flex justify-content-between  my-4">
                      <button @click="this.$router.go(-1)" class="btn btn-primary rounded submit px-4"
                              type="button">Back</button>
                      <button @click="this.$router.go(-1)" class="btn btn-primary rounded px-4"
                              type="submit">Save</button>
                  </div>
              </form>
              <form v-else @submit.prevent="seqRun" class="add-doctor-form">
                  <div class="d-flex flex-column align-items-start">
                      <!-- diagnosis main content -->
                      <div class="form-group d-flex justify-content-start gap-1 mt-2 ms-5">
                          <span class="d-flex align-items-center">Visit Date<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_log" width="10px" height="10px"></span>
                          <input class="form-control" type="date" v-model="req_body.visit_date"
                              style="width: 40vw;" required>
                      </div>


                      <div class="form-group d-flex justify-content-start mt-2 ms-5">
                          <span class="d-flex align-items-center pe-1">Visit Time<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_log" width="10px" height="10px"></span>
                          <input class="form-control" type="time" v-model="req_body.visit_time"
                              style="width: 40vw;">
                      </div>

                      <div class="form-group d-flex justify-content-start gap-1 mt-2 ms-5">
                          <label class="d-flex align-items-center">Visit Type<img
                                  src="/important_sign_asterisk.png"
                                  alt="important_logo" height=" 10px"></label>
                          <input class="form-control" type="text" v-model="req_body.visit_type"
                              placeholder="Eg: In person, online" style="width: 40vw;" required>
                      </div>


                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Test Done <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.test_done"
                              placeholder="Eg: ECG(Electrocardiogram), BP(Blood Pressures) etc"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Diagnosis <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.diagnosis"
                              placeholder="Eg: Type 2 Diabetes, Hypertension, Common Cold etc"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Prescription <img
                                  src="/important_sign_asterisk.png" alt=""
                                  height="10px"></span>
                          <textarea class="form-control" aria-label="With textarea" 
                              placeholder="Eg: Follow a low-sugar diet, walk 30 min daily, Do execercise etc" v-model="req_body.prescription"
                              required></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine100</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_100"
                              placeholder="Medicines which have to take at the morning time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine001</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_001"
                              placeholder="Medicines which have to take at the night time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine101</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_101"
                              placeholder="Medicines which have to take at the morning and the night time."></textarea>
                      </div>

                      <div class="input-group d-flex justify-content-start mt-3">
                          <span class="input-group-text">Medicine011</span>
                          <textarea class="form-control" aria-label="With textarea" v-model="req_body.med_011"
                              placeholder="Medicines which have to take at the evening and the night time."></textarea>
                      </div>

                  </div>
                  <div class="d-flex justify-content-between  my-4">
                      <button @click="this.$router.go(-1)" class="btn btn-primary rounded submit px-4"
                              type="button">Back</button>
                      <button class="btn btn-primary rounded px-4"
                              type="submit">Save</button>
                  </div>
              </form>
          </div>
      </div>
  </section>

</template>