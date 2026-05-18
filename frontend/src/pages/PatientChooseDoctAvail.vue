<script>
import axios from 'axios';
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';


    export default {
        data(){
            return {
                doctor_ava:[],
                date:"",
                doct_ava_id:"",
                shift:"",
                patient_message:""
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
            async setAvailabilityForPatient(status){
                try{
                    let req_body={}
                    if (this.shift===0){
                        req_body= {"first_shift":status}
                    }else{
                        req_body={"sec_shift":status}
                    }
                    const res= await axios.patch(`http://127.0.0.1:5000/api/availabilityById/${this.doct_ava_id}`, JSON.stringify(req_body), {
                        "headers":{
                            "Content-Type":"application/json",
                            "Access-Control-Allow-Origin":"*",
                            "Authorization":`Bearer ${this.userStore.token}`
                        }
                    })
                    
                    return res?.data?.message

                }catch(e){
                    alert(`Unable to update this appointment information in doctor availability! \n ${e}`)
                }
            },

            async buildAppoint(){
                try{
                    let appointment_s_time="";
                    let appointment_e_time="";
                    let shift_name=""
                    if (this.shift===0){
                        appointment_s_time= "08:00"
                        appointment_e_time= "12:00"
                        shift_name="first_shift"
                    }else{
                        appointment_s_time= "16:00"
                        appointment_e_time= "21:00"
                        shift_name="sec_shift"
                    }

                    const req_body={
                       "patient_id":localStorage.getItem('patient_id'),
                       "doctor_id":this.doctor_id,
                       "appointment_date": this.date ,
                       "patient_message":this.patient_message? this.patient_message: "Help me out",
                       "status":"unchecked",
                       "appointment_s_time":appointment_s_time,
                       "appointment_e_time":appointment_e_time,
                       "doctor_avail_id":this.doct_ava_id,
                       "doctor_shift":shift_name,
                    }

                    const res= await axios.post("http://127.0.0.1:5000/api/appointment_create", JSON.stringify(req_body), {
                        "headers":{
                            "Content-Type":"application/json",
                            "Access-Control-Allow-Origin":"*",
                            "Authorization":`Bearer ${this.userStore.token}`
                        }
                    })

                    const data= res?.data
                    alert("A appointment is now booked!")
                    return data

                }catch(e){
                    alert(`Unable to make an appointment \n ${e}`)
                }
            },
            async firstAvailThenAppoint(){
                const res= await this.setAvailabilityForPatient("pending")

                let buildRes=null;
                if (res){
                    buildRes = await this.buildAppoint()
                }
                console.log(buildRes)

                if (!buildRes){
                    await this.setAvailabilityForPatient("available")
                }
                location.reload()
            },


            colorDecider(val){
                if (val==="notDecided"){
                    return "text-light"
                }else if (val==="pending"){
                    return "text-warning"
                }else if (val==="booked"){
                    return "text-primary"
                }else{
                    return "text-danger"
                }
            },
            setAvaIdAndShift(date,ava_id, shift){
                if(this.doct_ava_id===ava_id && this.shift===shift){
                    this.doct_ava_id=""
                    this.shift=""
                    this.date= ""
                }else{
                    this.doct_ava_id= ava_id
                    this.shift= shift
                    this.date= date
                }
            },
            buttonColorDecider(ava_id, shift){
                if (this.doct_ava_id===ava_id && this.shift===shift){
                    return "btn btn-info"
                }else{
                    return "btn btn-success"
                }
            }


            
        },
        computed:{
            ...mapStores(useUserStore),
        },
        async mounted(){
            this.getDoctorAvailability(this.doctor_id)
        }
    }

</script>

<template>
    <div class="container-fluid p-3 text-center bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow">
        <form class="px-2 mt-2" @submit.prevent="firstAvailThenAppoint">
            <div class="row mb-2">
                <span class="col"><img src="/logo.png" alt="log_img" width="50px" height="50px"></span>
                <span class="col text-center fs-3 my-0">AVAILABILITY</span>
                <div class="col"><button class="btn btn-primary fs-5" type="submit"><span class="text-info fs-4"><i class="bi bi-box-arrow-in-down"></i></span> Book</button></div>
            </div>
            <div class="row table-responsive">
                <table class="table table-success table-bordered">
                    <thead>
                        <tr>
                            <th class="" scope="col">S.No</th>
                            <th class="" scope="col">Date</th>
                            <th class="" scope="col">First Shift</th>
                            <th class="" scope="col">Second Shift</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="(ava, index) in doctor_ava" :key="ava.id">
                            <th class="" scope="row">{{index+1}}</th>
                            <td class="">{{ava?.date}}</td>
                            <!-- for first shift -->
                            <td v-if="ava?.first_shift==='available'"><button @click="setAvaIdAndShift(ava?.date,ava.id, 0)" :class="buttonColorDecider(ava.id, 0)" type="button">08:00-12:00</button></td>
                            <td v-else :class="colorDecider(ava?.first_shift)">08:00-12:00
                            </td>
                            <!-- for second shift -->
                            <td v-if="ava?.sec_shift==='available'"><button @click="setAvaIdAndShift(ava?.date,ava.id, 1)" :class="buttonColorDecider(ava.id, 1)" type="button">16:00-21:00</button>
                            </td>
                            <td v-else :class="colorDecider(ava?.sec_shift)">16:00-21:00
                            </td>
                        </tr>
                    </tbody>
                </table>  
            </div>
            <div class="row">
                <div class="input-group mb-2">
                    <span class="input-group-text">Any Message?</span>
                    <textarea v-model="patient_message" class="form-control" aria-label="With textarea"
                        placeholder="Eg: I've been feeling unwell for the past few days-experiencing mild fever, fatigue, and a sore throat."></textarea>
                </div>
            </div>
        </form>
    </div>
</template>

<style></style>