<script>
import {useUserStore} from "@/stores/user.js"
import axios from "axios"
import {Bar, Line} from 'vue-chartjs'
import { Chart } from "chart.js/auto";
import { Bubble } from "vue-chartjs";
import TopSixDoctors from "@/pages/TopSixDoctors.vue";
import TopSixAppointments from "@/pages/TopSixAppointments.vue";
import TopSixPatients from "@/pages/TopSixPatients.vue";

export default {
  components:{
    Bar,
    Line,
    TopSixDoctors,
    TopSixAppointments,
    TopSixPatients
  },  
  data(){
    return {
    recent_role:"doctor",
    base_url: "http://127.0.0.1:5000/api",
    patient_loading: false,
    top_6_patients: [],
    appoint_loading: false,
    top_6_appoints: [],
    data:null,
    front_like_data_loading:false,
    patients_c:null,
    doctors_c:null,
    appoints_c:null,
    dept_docts_bar_data:{
        type:'bar',
        labels: null,
        datasets: [{
          label:"Department Wise Total Number Of Doctors",
          data:null,
          backgroundColor:[
            'rgba(255, 99, 132, 0.5)',
            'rgba(255, 159, 64, 0.5)',
            'rgba(255, 205, 86, 0.5)',
            'rgba(75, 192, 192, 0.5)',
            'rgba(54, 162, 235, 0.5)',
            'rgba(153, 102, 255, 0.5)',
            'rgba(201, 203, 207, 0.5)'
          ],
          borderColor:[
            'rgb(255, 99, 132)',
            'rgb(255, 159, 64)',
            'rgb(255, 205, 86)',
            'rgb(75, 192, 192)',
            'rgb(54, 162, 235)',
            'rgb(153, 102, 255)',
            'rgb(201, 203, 207)'            
          ],
          borderWidth:1
        }]
    },
    options:{
      responsive: true,
      scales:{
        x:{
          ticks:{
            color:'black' // X-axis label color
          }
        },
        y:{
          ticks:{
            color:"black"
          }
        }
      }
    },
    avail_depts_docts_data:[],
    avail_depts_docts_loading:false,

    months_appoints_counts:{},
    months_appoints_data:{
      type:"bar",
      labels:null,
      datasets:[{
        label:"Month Wise Number Of Appointments",
        data:null,
        backgroundColor:[
          'rgba(255, 99, 132, 0.5)',
          'rgba(255, 159, 64, 0.5)',
          'rgba(255, 205, 86, 0.5)',
          'rgba(75, 192, 192, 0.5)',
          'rgba(54, 162, 235, 0.5)',
          'rgba(153, 102, 255, 0.5)',
          'rgba(201, 203, 207, 0.5)'
        ],
        borderColor:[
          'rgb(255, 99, 132)',
          'rgb(255, 159, 64)',
          'rgb(255, 205, 86)',
          'rgb(75, 192, 192)',
          'rgb(54, 162, 235)',
          'rgb(153, 102, 255)',
          'rgb(201, 203, 207)'            
        ],
        borderWidth:1
      }]
    },
    options_for_months_appoints:{
      responsive: true,
      scales:{
        x:{
          ticks:{
            color:'black'
          }
        },
        y:{
          ticks:{
            color:'black'
          }
        }
      },
      indexAxis:"y"
    },
    treatment_status_data:{
      type:'bar',
      labels:null,
      datasets:[{
        label:"Treatment Status Counts",
        data:null,
        borderColor:[
          'rgb(255, 99, 132)',
          'rgb(255, 159, 64)',
          'rgb(255, 205, 86)',
          'rgb(75, 192, 192)',
          'rgb(54, 162, 235)',
          'rgb(153, 102, 255)',
          'rgb(201, 203, 207)'            
        ],
        backgroundColor:[
          'rgba(255, 99, 132, 0.5)',
          'rgba(255, 159, 64, 0.5)',
          'rgba(255, 205, 86, 0.5)',
          'rgba(75, 192, 192, 0.5)',
          'rgba(54, 162, 235, 0.5)',
          'rgba(153, 102, 255, 0.5)',
          'rgba(201, 203, 207, 0.5)'
        ],
        borderWidth:1
      }]
    },
    options_for_treatment_status:{
      responsive:true,
      scales:{
        x:{
          ticks:{
            color:"black"
          }
        },
        y:{
          ticks:{
            color:'black'
          }
        }        
      }
    },

    appoints_status_data:{
      type:'bar',
      labels:null,
      datasets:[{
        label:"Appointments Status Counts",
        data:null,
        backgroundColor:[
          'rgba(255, 99, 132, 0.5)',
          'rgba(255, 159, 64, 0.5)',
          'rgba(255, 205, 86, 0.5)',
          'rgba(75, 192, 192, 0.5)',
          'rgba(54, 162, 235, 0.5)',
          'rgba(153, 102, 255, 0.5)',
          'rgba(201, 203, 207, 0.5)'          
        ],
        borderColor:[
          'rgb(255, 99, 132)',
          'rgb(255, 159, 64)',
          'rgb(255, 205, 86)',
          'rgb(75, 192, 192)',
          'rgb(54, 162, 235)',
          'rgb(153, 102, 255)',
          'rgb(201, 203, 207)'  
        ],
        borderWidth:1
      }]
    },
    options_for_appoints_status:{
      responsive:true,
      scales:{
        x:{
          ticks:{
            color:"black"
          }
        },
        y:{
          ticks:{
            color:"black"
          }
        }
      }
    }
    }
  },

  computed:{
    userStore(){
      return useUserStore()
    },
  },

  async mounted(){
    if (!this.userStore.isAdmin){

      alert("Only admin can login!")
      this.$router.push("/login")
      return
    }

    await this.getTopDoctors()
    await this.getTopPatients()
    await this.getTopAppoints()

    await this.get_frontPageData()

    if (this.data){
      this.animateValue(0, this.data.patients_c, 1000, "patients_c")
      this.animateValue(0, this.data.total_docts_c, 1000, "doctors_c")
      this.animateValue(0, this.data.appoints_c, 1000, "appoints_c")
    }

    await this.get_admin_data()

  },

  methods:{
    async getTopDoctors() {
      this.doct_loading = true
      try {
        const doctors = await axios.get(`${this.base_url}/doctors/top_6`, {
          "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Authorization": `Bearer ${this.userStore.token}`
          }
        })
        this.top_6_doctors = doctors && doctors.data ? doctors.data : []

      } catch (e) {
        alert(`Response are not being gotten for top six doctors!,\n ${e}`)
      } finally {
        this.doct_loading = false
      }
    },

    async getTopPatients() {
      try {
        this.patient_loading = true
        const patients = await axios.get(`${this.base_url}/patients/top_6`, {
          "headers": {
            'Content-Type': "application/json",
            "Access-Control-Allow-Origin": "*",
            "Authorization": `Bearer ${this.userStore.token}`
          }
        })
        this.top_6_patients = patients && patients.data ? patients.data : []
      } catch (e) {
        alert(`Response are not being gotten for top six patients!,\n ${e}`)
      } finally {
        this.patient_loading = false
      }
    },

    async getTopAppoints() {
      try {
        this.appoint_loading = true
        const appoints = await axios.get(`${this.base_url}/appointments/top_6`, {
          "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Authorization": `Bearer ${this.userStore.token}`
          }
        })
        this.top_6_appoints = appoints && appoints.data ? appoints.data : []
      } catch (e) {
        alert(`Response are not being gotten for top six Appointments!,\n ${e}`)
      } finally {
        this.appoint_loading = false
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
        const res= await axios.delete(`${this.base_url}/${obj}/${id}`, {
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
        const res= await axios.get(`${this.base_url}/${obj}/${id}/blacklist`, {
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

    async get_frontPageData(){
      try{
        this.front_like_data_loading=true
        const res= await axios.get(`${this.base_url}/front_page_data`, {
          "headers":{
            "Access-Control-Allow-Origin":"*",
            "Content-Type":"application/json",
          }
        })
        this.data= res?.data
        
        if (this.data){
          this.dept_docts_bar_data.labels = Object.keys(res.data.depart_doct_count)
          this.dept_docts_bar_data.datasets[0].data= Object.values(res.data.depart_doct_count)
        }

      }catch(e){
        alert(`Something went wront during fetching data of frontend!\n ${e}`)
      }finally{
        this.front_like_data_loading=false
      }
    },
    animateValue(start, end, duration, key){
      let startTime=null;

      const step=(timestamp)=>{
        if (!startTime) startTime=timestamp;

        const progress= Math.min((timestamp-startTime)/duration, 1);

        this[key]= (Math.floor(progress* (end-start))+ start)

        if (progress<1){
          window.requestAnimationFrame(step)
        }
      };
      window.requestAnimationFrame(step)
    },
    async get_admin_data(){
      try{
        this.avail_depts_docts_loading=true
        const res= await axios.get(`${this.base_url}/admin_dashboard_data`, {
          "headers":{
            "Access-Control-Allow-origin":"*",
            "Control-Access-Allow-Origin":"*",
            "Content-Type":"application/json",
            "Authorization":`Bearer ${this.userStore.token}`
          }
        })
        this.avail_depts_docts_data= res?.data?.next_7_avail_depts_docts

        if (res?.data){
          this.months_appoints_data.labels= Object.keys(res?.data.months_appoints_counts)
          this.months_appoints_data.datasets[0].data= Object.values(res?.data.months_appoints_counts)


          this.treatment_status_data.labels= Object.keys(res?.data.treatment_status_info)
          this.treatment_status_data.datasets[0].data= Object.values(res?.data.treatment_status_info)

          this.appoints_status_data.labels= Object.keys(res?.data.appoints_status_info)
          this.appoints_status_data.datasets[0].data= Object.values(res?.data.appoints_status_info)

      
        }


      }catch(e){
        alert(`Somethings went wrong during admin plot data collection\n ${e}`)
      }finally{
        this.avail_depts_docts_loading=false
      }
    },

    recentRoleChanger(role){
      this.recent_role=role
    }

  },

}

</script>

<template>
  <div class="container-fluid">
    <div class="row my-4">
      <!-- for admin data informations -->
      <section class="col-md-8">
        <div class="container-fluid mb-4 bg-primary bg-opacity-25 rounded-3 shadow-sm" style="height: 100%;">
          <div class="row">
            <!-- Graphs -->
            <!-- Depart wise total number of doctors -->
            <div class="col-md-6">
              <div v-if="dept_docts_bar_data.labels">
                <Bar :data="dept_docts_bar_data" :options="options"/>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
            <div class="col-md-6">
              <div v-if="months_appoints_data.labels">
                <Bar :data="months_appoints_data" :options="options_for_months_appoints" />
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>          
          </div>
          
          <div class="row px-4 py-4 gap-2">
            <!-- total patients -->
            <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
              <div v-if="front_like_data_loading===false" class="p-3">
                <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-person-heart"></i></span>
                <p class="fs-4 mt-2 fw-bolder">{{patients_c }}</p>
                <p class="fs-5">Happy Patients</p>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
            <!-- total doctors -->
            <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
              <div v-if="front_like_data_loading===false" class="p-3">
                <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-person-gear"></i></span>
                <p class="fs-4 mt-2 fw-bolder">{{ doctors_c }}</p>
                <p class="fs-5">Expert Doctors</p>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
            <!-- total appointments -->
            <div class="col bg-secondary bg-opacity-25 rounded-3 shadow-sm">
              <div v-if="front_like_data_loading===false" class="p-3">
                <span class="p-2 fs-5 rounded-2 bg-info bg-opacity-50"><i class="text-success bi bi-layout-text-window-reverse"></i></span>
                <p class="fs-4 mt-2 fw-bolder">{{ appoints_c }}</p>
                <p class="fs-5">Appointments</p>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
          </div>

          <!-- Next 7 days doctor availability , department wise -->
          <div class="row row-cols-5 row-cols-md-6 px-4 pb-4">
            <div v-if="avail_depts_docts_data.length===0" class="p-4 bg-secondary bg-opacity-25 rounded-3 shadow-sm">
              <p class="fs-5">Any Doctor Has Not Confirmed Their Availability For Next 7 Days!</p>
            </div>
            <div v-else-if="avail_depts_docts_data" v-for="avail in this.avail_depts_docts_data" class="col card p-4 bg-secondary bg-opacity-25 rounded-3 shadow-sm">
              <p class="fs-5 fw-semibold text-primary">Date: {{ avail.date }}</p>
              <p class="fs-6">{{ avail.dept}}</p>
              <p class="fs-5">Doctors Available: <span class="fw-bolder">{{avail.freq}}</span></p>
            </div>
            <div v-else class="text-center">
              <div class="spinner-border text-primary"></div>
            </div>
          </div>

          <!-- Treatment status wise counts -->
          <div class="row">
            <div class="col-md-6">
              <div v-if="treatment_status_data.labels">
                <Bar :data="treatment_status_data" :options="options_for_treatment_status"/>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
            <!-- Appoints status counts -->
            <div class="col-md-6">
              <div v-if="appoints_status_data.labels">
                <Bar :data="appoints_status_data" :options="options_for_appoints_status"/>
              </div>
              <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- for recent data tables -->
      <section class="col" style="height: 100%;">
        <!-- options to change recent -->
        <div class="card text-center bg-primary bg-opacity-25 rounded-4 shadow-sm">
          <span class="fs-5 text-primary">Recent Register:</span>
          <div class="card-header">
            <ul class="nav nav-tabs card-header-tabs gap-1">
              <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
                <button @click="recentRoleChanger('doctor')" class="nav-link fw-semibold">Doctors</button>
              </li>
              <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
                <button @click="recentRoleChanger('patient')" class="nav-link fw-semibold">Patients</button>
              </li>
              <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
                <button @click="recentRoleChanger('appointment')" class="nav-link fw-semibold">Appointments</button>
              </li>
            </ul>
          </div>
          <div class="card-body">
            <div v-if="recent_role==='appointment'"><TopSixAppointments/></div>
            <div v-else-if="recent_role==='patient'"><TopSixPatients/></div>
            <div v-else><TopSixDoctors/></div>
          </div>
        </div>

      </section>
    </div>

    <!-- Here admin can search patient doctor appointments -->
    <div class="row mx-1 my-4">
      <div class="card bg-primary bg-opacity-25 rounded-4 shadow-sm">
        <div class="card-header">
          <ul class="nav nav-tabs card-header-tabs gap-1">
            <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
              <RouterLink :to="{name:'doctors'}" class="nav-link fw-semibold">Search-Doctors</RouterLink>
            </li>
            <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
              <RouterLink :to="{name:'patients'}" class="nav-link fw-semibold">Search-Patients</RouterLink>
            </li>
            <li class="nav-item bg-secondary bg-opacity-25 rounded-1">
              <RouterLink :to="{name:'appointments'}" class="nav-link fw-semibold">Search-Appointments</RouterLink>
            </li>
          </ul>
        </div>
        <div class="card-body">
          <RouterView></RouterView>
        </div>

      </div>
    </div>
  </div>

</template>

