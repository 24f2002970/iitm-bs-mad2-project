<script>
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';
import axios from 'axios';

export default {
  data(){
    return {
      patient:null
    }
  },
  async created(){

    const user= this.userStore.user || null
    if (!user || !this.userStore.token) return this.$router.push("/login")

    await this.getId(user.id)
    if (this.userStore.patient_id){
        this.fetchMe()
    }
    
  },

  computed:{
    ...mapStores(useUserStore)
  },

  methods:{
    logout(){
      this.userStore.logout()
      this.$router.push("/")
    },
    async getId(id){
        try{
            const res= await axios.get(`http://127.0.0.1:5000/api/user/${id}`, {
            "headers":{
                "Content-Type":"application/json",
                "Access-Control-Allow-Origin":"*",
                "Authorization":`Bearer ${this.userStore.token}`
            }
            })

            const role_id= res.data?.id ?? null
            this.userStore.patient_id = role_id
            this.userStore.setRoleId(role_id)



        }catch(e){
            alert(`Not getting any response from user resource api!\n, ${e}`)
        }finally{
            this.patient_appoint_loading=false
        }
    },

    async fetchMe(){
        this.patient_appoint_loading=true
        try{
            const res= await axios.get(`http://127.0.0.1:5000/api/patient/${this.userStore.patient_id}`, {
            "headers":{
                "Content-Type":"application/json",
                "Access-Control-Allow-Origin":"*",
                "Authorization":`Bearer ${this.userStore.token}`
            }
            })

            this.patient= res.data || null



        }catch(e){
            alert(`Not getting any response from user resource api!\n, ${e}`)
        }finally{
            this.patient_appoint_loading=false
        }
    },
  }
}
</script>

<template>

  <nav class="navbar bg-primary-subtle bg-opacity-10 navbar-slick navbar-expand-lg navbar-dark py-2" data-navbar-dark-on-scroll="data-navbar-dark-on-scroll">
    <div class="d-flex flex-wrap ms-4">
      <RouterLink class="navbar-brand d-flex justify-content-center align-items-center py-3" to="/">
        <img src="/logo.png" alt="Logo" width="40" height="40"
          class="d-inline-block align-text-top">
        <span class="ms-1 text-success">MEDICAL CARE</span>
        <span class="text-success fs-4 ms-3">HMS</span>
      </RouterLink>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavDropdown"
        aria-controls="navbarNavDropdown" aria-expanded="false" aria-label="Toggle navigation">
        <span class="text-success border border-2 p-2 rounded-3 material-symbols-outlined">
          Menu
        </span>
      </button>
      <div class="collapse navbar-collapse ms-5" id="navbarNavDropdown">
        <ul class="navbar-nav gap-4">
          <li class="nav-item bg-light-subtle rounded-3">
            <div class="dropdown">
              <button type="button" class="btn d-flex align-items-center fs-5 dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
                <i class="text-info mt-1 bi bi-person-circle"></i><span class="text-success ps-1">Profile</span>
              </button>
              <div class="dropdown-menu px-1">
                <div v-if="patient" class="card bg-primary bg-opacity-25 rounded-3" style="width: 540px;">
                  <div class="row g-0">
                    <div class="col-md-8">
                      <div class="card-body">
                        <h5 class="card-title">{{ patient.name }}</h5>
                        <div class="container-fluid">
                          <div class="row">
                            <div class="col"><span class="fw-semibold">Age: </span>{{ patient.age }}</div>
                          </div>
                        </div>
                        <p class="card-text"><small class="text-body-secondary">Last updated <span class="fw-semibold">{{patient.updated_at}}</span></small></p>
                      </div>
                    </div>
                  </div>
                </div>
                <div v-else class="text-center">
                  <div class="spinner-border text-primary"></div>
                </div>
              </div>
            </div>
          </li>
          <li class="nav-item bg-light-subtle rounded-3">
            <RouterLink class="nav-link active btn" aria-current="page" :to="`/patientEditProfile/${userStore.patient_id}`"><div class="d-flex align-items-center fs-5"><span class="text-success pe-1">Edit profile</span><i class="text-info mt-1 bi bi-pencil-square"></i></div></RouterLink>
          </li>
          <li class="nav-item bg-light-subtle rounded-3">
            <RouterLink class="nav-link active" aria-current="page" :to="`/patientHist/${userStore.patient_id}`"><div class="d-flex align-items-center fs-5"><span class="text-success pe-1">History</span><i class="text-info mt-1 bi bi-clock-history"></i></div></RouterLink>
          </li>
          <li class="nav-item bg-light-subtle rounded-3">
            <button class="nav-link active btn" @click  ="logout()"><div class="d-flex align-items-center fs-5"><span class="text-success pe-1">Logout</span><i class="text-info mt-1 bi bi-box-arrow-right"></i></div></button>
          </li>
        </ul>
      </div>
    </div>
  </nav>





  <!-- <nav class="navbar navbar-slick navbar-expand-lg navbar-dark py-2"
    data-navbar-dark-on-scroll="data-navbar-dark-on-scroll" style="background-color: rgba(0, 0, 0, 0);">
    <div class="container container-wide-xl">
        <a class="navbar-brand d-flex justify-content-center align-items-center py-3" href="#">
            <img src="/logo.png" alt="Logo" width="40" height="40"
                class="d-inline-block align-text-top">
            <span class="ms-1 text-success">MEDICAL CARE</span>
            <span class="text-success fs-4 ms-3">Patient ({{}})</span>
        </a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
            data-bs-target="#navbarNavDropdown" aria-controls="navbarNavDropdown" aria-expanded="false"
            aria-label="Toggle navigation">
            <span class="material-symbols-outlined">
                menu
            </span>
        </button>
        <div class="collapse navbar-collapse ms-5" id="navbarNavDropdown">
            <ul class="navbar-nav">
                <li class="nav-item">
                    <RouterLink class="nav-link active" aria-current="page" :to="`/patientEditProfile/${userStore.patient_id}`">Edit profile</RouterLink>
                </li>
                <li class="nav-item">
                    <RouterLink class="nav-link active" aria-current="page" :to="`/patientHist/${userStore.patient_id}`">History</RouterLink>
                </li>
                <li>
                    <button @click="logout()" class="nav-link active">Logout</button>
                </li>
            </ul>
        </div>
    </div>
</nav> -->



</template>
