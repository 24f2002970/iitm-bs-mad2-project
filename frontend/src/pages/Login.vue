<script>
import axios from 'axios';
import {useUserStore} from "@/stores/user.js"


export default {
  data(){
    return {
        formData:{
          username:"",
          password:""
        },
        token:"",
        error:"",
        userStore:"",
        loading:false,
        user:""
    }
  },
  created(){
    this.userStore= useUserStore()
  },

  methods:{
    async loginUser(){
      this.loading=true
      try{
        const res= await axios.post("http://127.0.0.1:5000/api/auth/login", JSON.stringify(this.formData), {
          "headers":{
            "Content-Type":"application/json",
            "Access-Control-Allow-Origin":"*"
          }
        })
        
        this.token= res.data.access_token
        this.user= res.data.user
  
        this.userStore.setToken(res.data.access_token)
        this.userStore.setUser(res.data.user)
  
        if (this.userStore.isAdmin){
          this.$router.push("/admin_dashboard")
        }
        else if (this.userStore.role==="patient") {
          this.$router.push("/patient_dashboard")
        } else {
          this.$router.push("/doctor_dashboard")
        }

      }catch(e){
        this.error = e.response?.data?.message || "Wrong credentials, Try again!"
      }finally{
        this.loading=false
      }

    }
  }
}
</script>

<template>
  <section class="login-section">
    <div class="container mt-5">
      <div class="row align-items-center justify-content-center">
        <div class="col-md-6 col-lg-4 bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow ">
          <div>
            <RouterLink to="/" class="fs-5"><i class="bi bi-x-lg"></i></RouterLink>
            <div class="img-cover d-flex justify-content-center">
                <img src="/logo.png" alt="log_img" width="75px" height="75px">
            </div>
            <p class="text-center fs-3 my-0">MEDICAL CARE</p>
            <p class="text-center mb-2 fst-italic fs-5">innovative</p>
            <form class="login-form px-3" @submit.prevent="loginUser">
              <div class="form-group mb-3">
                <p v-if="error">{{error}}</p>
              </div>
              <div class="form-group mb-3">
                  <div class="icon d-flex align-items-center justify-content-center">
                    <span class="icon-group-text me-1"><i class="bi bi-person-lines-fill"></i></span>
                    <input v-model="this.formData.username" type="text" class="form-control" placeholder="Username"
                        required>
                  </div>
              </div>
              <div class="form-group mb-5">
                <div class="icon d-flex align-items-center justify-content-center">
                    <span class="icon-group-text me-1"><i class="bi bi-shield-lock-fill"></i></span>
                    <input v-model="this.formData.password" type="password" class="form-control" placeholder="Password"
                        required>
                </div>
              </div>
              <div v-if="loading" class="text-center my-4">
                <div class="spinner-border text-primary"></div>
              </div>
              <div class="text-center"><button type="submit" class="btn btn-primary">Login</button></div>
            </form>
            <div class="w-100 text-center mt-4 mb-2 text">
                <p class="mb-0">Don't have an account ?</p>
                <RouterLink to="/register">Register</RouterLink>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style>
  login {
      background: #6ec2ff;
      background: linear-gradient(90deg, rgba(110, 194, 255, 0.9) 0%, rgba(234, 196, 255, 0.96) 100%);
      background-repeat: repeat;
      background-size: auto, cover;
  }
</style>