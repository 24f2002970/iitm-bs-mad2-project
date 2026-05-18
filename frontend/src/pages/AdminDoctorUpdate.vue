<script>
  import axios from 'axios';
  import { useUserStore } from '@/stores/user';

  export default {
    data(){
      return {
        doctorCreatingAttrib:{
          "username":"",
          "password":"",
          "email":"",
          "name":"",
          "experience":"",
          "specialization":"",
          "about":"",
          "dept_id":"",
          "rating":"",
          "photo_path":"",
          "blacklist":false
        },
        doctor_id: null, 
        loading:false
      }
    },
    computed:{
      userStore(){
        return useUserStore()
      },
    },
    mounted(){
      this.doctor_id= this.$route.params.id || null

      if (this.doctor_id){
        this.getDoctor()
      }
    },

    methods:{
      async getDoctor(){
        this.loading=true
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/doctor/${this.doctor_id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })
          const doctor= res.data
          this.doctorCreatingAttrib.username = doctor.user.username
          this.doctorCreatingAttrib.email= doctor.user.email
          this.doctorCreatingAttrib.name= doctor.name
          this.doctorCreatingAttrib.experience= doctor.experience
          this.doctorCreatingAttrib.specialization= doctor.specialization
          this.doctorCreatingAttrib.about= doctor.about
          this.doctorCreatingAttrib.dept_id= doctor.dept_id
          this.doctorCreatingAttrib.rating= doctor.rating
          this.doctorCreatingAttrib.photo_path= doctor.photo_path

        }catch(e){
          alert(`Not getting doctor of id ${id}!\n ${e}`)
        }finally{
          this.loading=false
        }
      },



      async updateDoctor(id){
        try{
          this.loading=true
          const res= await axios.put(`http://127.0.0.1:5000/api/doctor/${id}`, JSON.stringify(this.doctorCreatingAttrib), {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          alert(`Doctor ${res.data.name} is updated!`)
          this.$router.push("/admin_dashboard")
        }catch(e){
          alert(`Not getting doctor of id ${id}!\n ${e}`)
        }finally{
          this.loading=false
        }
      },
      handlePhotoUpload(event){
        this.photo_path= event.target.files[0]
      }
    }
  }

</script>

<template>
  <div v-if="loading" class="text-center my-4">
    <div class="spinner-border text-primary"></div>
  </div>
  <section
      v-else class="add-doctor container bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow pt-2 px-4">
      <div class="row">
          <div class="col-1 img-cover d-flex justify-content-center">
              <img src="/logo.png" alt="log_img" width="43px" height="43px">
          </div>
          <div class="col-11 d-flex align-items-center">
              <h4>Add New Doctor:</h4>
          </div>
      </div>

      <div class="row doctor-card mt-5">
          <div class="col-md-10 col-lg-12">
            <form class="add-doctor-form" @submit.prevent="updateDoctor(this.doctor_id)" enctype="multipart/form-data">
                <div class="d-flex flex-column align-items-start">
                    <!-- doctor main content -->
                    <div class="form-group d-flex justify-content-start gap-2 mt-3">                 
                        <span class="d-flex align-items-center">Upload Photo</span>
                        <input @change="handlePhotoUpload" class="form-control" type="file" name="photo" accept="image/*" capture="user"
                              style="width: 40vw;">
                    </div>
                    <div class="form-group d-flex justify-content-start gap-5 mt-3">
                        <span class="d-flex align-items-center pe-1">Name <img
                                src="/important_sign_asterisk.png" alt="important_log" width="10px"
                                height="10px"></span>
                        <input v-model="doctorCreatingAttrib.name" class="form-control" type="text" name="doct_name" placeholder="Eg: Dr neha"
                            required style="width: 40vw;">
                    </div>
                    <div class="form-group d-flex justify-content-start gap-4 mt-3">
                        <span class="d-flex align-items-center">Username <img
                                src="/important_sign_asterisk.png" alt="important_log" width="10px"
                                height="10px"></span>
                        <input v-model="doctorCreatingAttrib.username" class="form-control" type="text" name="doct_username" placeholder="Eg: dr_neha"
                            required style="width: 40vw;">
                    </div>
                    <div class="form-group d-flex justify-content-start gap-4 mt-3">
                        <span class="d-flex align-items-center pe-1">Password <img
                                src="/important_sign_asterisk.png" alt="important_log" width="10px"
                                height="10px"></span>
                        <input v-model="doctorCreatingAttrib.password" class="form-control" type="password" name="doct_password" required
                            style="width: 40vw;">
                    </div>

                    <div class="form-group d-flex justify-content-start gap-2 mt-3">
                        <span class="d-flex align-items-center">Specialization</span>
                        <input v-model="doctorCreatingAttrib.specialization" class="form-control" type="text" name="doct_special"
                            placeholder="Eg: Cardiology, Neurology etc" style="width: 40vw;">
                    </div>

                    <div class="form-group d-flex justify-content-start gap-3 mt-3">
                        <label class="d-flex align-items-center pe-1">Experience<img
                                src="/important_sign_asterisk.png" alt="important_logo"
                                height=" 10px"></label>
                        <input v-model="doctorCreatingAttrib.experience" class="form-control" type="text" name="doct_experience"
                            placeholder="Eg: 20 year, 14 year etc" required style="width: 40vw;">
                    </div>

                    <div class="form-group d-flex justify-content-start gap-5 mt-3">
                        <label class="d-flex align-items-center">Rating <img
                                src="/important_sign_asterisk.png" alt="important_logo"
                                height=" 10px"></label>
                        <input v-model="doctorCreatingAttrib.rating" class="form-control" type="text" name="doct_rating"
                            placeholder="Eg: 4.2, 3.3 etc" 
                            required style="width: 40vw;">
                    </div>

                    <div class="form-group d-flex justify-content-start gap-2 mt-3">
                        <label class="d-flex align-items-center">Department id <img
                                src="/important_sign_asterisk.png" alt="important_logo"
                                height=" 10px"></label>
                        <input v-model="doctorCreatingAttrib.dept_id" class="form-control" type="text" name="doct_dept"
                            placeholder="Eg: Orthopedics, Dermatology" required style="width: 40vw;">
                    </div>

                    <!-- <div class="input-group d-flex justify-content-start mt-3">
                        <span class="input-group-text">About Department</span>
                        <textarea class="form-control" aria-label="With textarea" name="about_dept"
                            id="about-dept"
                            placeholder="Eg: Focuses on diagnosing and treating heart-related diseases and conditions."></textarea>
                    </div> -->

                    <div class="input-group d-flex justify-content-start mt-3">
                        <span class="input-group-text">About Doctor</span>
                        <textarea v-model="doctorCreatingAttrib.about" class="form-control" aria-label="With textarea" name="about_doct"
                            id="about-doct"
                            placeholder="Eg: A senior cardiologist known for his expertise in treating complex heart conditions and performing minimally invasive cardiac procedures. He has helped hundreds of patients lead healthier lives through preventive heart care."></textarea>
                    </div>

                </div>
                <div class="d-flex justify-content-between my-4">
                    <button @click="this.$router.go(-1)" class="btn form-control btn-primary rounded submit px-4"
                            type="button">Back</button>
                    <span><button class="btn form-control btn-primary rounded"
                            type="submit">Update</button></span>
                </div>
            </form>
          </div>
      </div>
  </section>

</template>

<style></style>