<script>
  import axios from 'axios';
  import { useUserStore } from '@/stores/user';
  import { mapStores } from 'pinia';

  export default {
    data(){
      return {
        doctor_ava:"",
        ava_request_body:{},
        textCondition:["booked", "pending"]
      }
    },
    props:{
      doctor_id:Number
    },
    methods:{
      async getDoctorAvailability(id){
        try{
          const res= await axios.get(`http://127.0.0.1:5000/api/availability/${id}`, {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          this.doctor_ava= res.data?.next_7_ava ?? ""

        }catch(e){
          alert(`Unable to fetch doctor availability of id ${id} !`)
        }
      },

      async setDoctorAvailability(){
        try{
          const res= await axios.patch(`http://127.0.0.1:5000/api/availability/${this.doctor_id}`, JSON.stringify(this.ava_request_body), {
            "headers":{
              "Content-Type":"application/json",
              "Access-Control-Allow-Origin":"*",
              "Authorization":`Bearer ${this.userStore.token}`
            }
          })

          const response= res.data?.message
          alert(response)
          this.userStore.doctor_id=this.doctor_id
          this.$router.push("/doctor_dashboard")

        }catch{
          alert("Unable to set doctor availability!")
        }
      },

      bottonColorDecider(val){
        if (val==="notDecided"){
          return "btn btn-light"
        }else if(val==="available"){
          return "btn btn-success"
        }else{
          return "btn btn-danger"
        }
      },
      changeCondition(cond){
        if(cond==="notDecided"){
          return "available"
        }else if (cond==="available"){
          return "notAvailable"
        }else{
          return "notDecided"
        }
      },

      changeStatus(date, slot,current_cond){
        this.ava_request_body[date][slot]= this.changeCondition(current_cond)
      },
      textColorDecider(status){
        if (status==="booked"){
          return "text-primary"
        }
        if (status==="pending"){
          return "text-warning"
        }
      }

    },
    computed:{
      ...mapStores(useUserStore)
    },
    async mounted(){
      await this.getDoctorAvailability(this.doctor_id)

      if (this.doctor_ava){
        const ava= {...this.doctor_ava}

        for(let i=0; i<7; i++){
          this.ava_request_body[ava[i].date]=[ava[i].first_shift, ava[i].sec_shift]
        }
      }

    }
  }

</script>

<template>
  <div class="container-fluid my-4 p-3 text-center bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow">
      <form class="px-2 mt-2" @submit.prevent="setDoctorAvailability">
        <div class="row mb-2">
          <span class="col"><img src="/logo.png" alt="log_img" width="50px" height="50px"></span>
          <span class="col text-center fs-3 my-0">AVAILABILITY</span>
          <div class="col"><button class="btn btn-primary fs-5" type="submit"><span class="text-info fs-4"><i class="bi bi-box-arrow-in-down"></i></span> Save</button></div>
        </div>
        <div class="row">
          <table class="table text-center table-bordered">
            <thead class="table-primary">
                <tr>
                    <th scope="col">S.No</th>
                    <th scope="col">Date</th>
                    <th scope="col">First Shift</th>
                    <th scope="col">Second Shift</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="ava in doctor_ava" :key="ava.id" class="table-success">
                    <th scope="row">{{ ava.id }}</th>
                    <td>{{ava.date}}</td>
                    <td>
                      <button v-if="!textCondition.includes(ava_request_body?.[ava.date]?.[0])" @click="changeStatus(ava.date, 0, ava_request_body[ava.date][0])" type="button"
                      :class="bottonColorDecider(ava_request_body?.[ava.date]?.[0])"
                      >08:00 -
                      12:00</button>
                      <div v-else :class="textColorDecider(ava_request_body?.[ava.date]?.[0])">08:00-12:00</div>
                    </td>
                    <td>
                      <button v-if="!textCondition.includes(ava_request_body?.[ava.date]?.[1])" @click="changeStatus(ava.date, 1, ava_request_body[ava.date][1])" type="button"
                      :class="bottonColorDecider(ava_request_body?.[ava.date]?.[1])"
                      >16:00 -
                      21:00</button>
                      <div v-else :class="textColorDecider(ava_request_body?.[ava.date]?.[1])">16:00-21:00</div>
                    </td>
                </tr>
            </tbody>
          </table>
        </div>
      </form>

  </div>

</template>