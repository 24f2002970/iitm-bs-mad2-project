<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';


export default {
    data(){
        return {
            search:null,
            minAppointDate:null,
            maxAppointDate:null,
            status:null,
            searchTimeout:null,
            debounceSearch:null,
            debounceMinAppointDate:null,
            debounceMaxAppointDate:null,
            debounceStatus:null,
        }
    },
    props:{
        doctor:Object
    },
    computed:{
        ...mapStores(useUserStore),

        filteredAppoints(){
            const q= this.debounceSearch? String(this.debounceSearch).trim().toLowerCase() :null
            const minAppointDate= this.debounceMinAppointDate? new Date(this.debounceMinAppointDate): null
            const maxAppointDate= this.debounceMaxAppointDate? new Date(this.debounceMaxAppointDate):null 
            const status= this.debounceStatus? String(this.debounceStatus).trim().toLowerCase():null


            return this.doctor.appointments.filter((appoint)=>{

                if (status && appoint.status!==status){
                    return false
                }
                const appointDate= new Date(appoint.appointment_date);
                if (minAppointDate && maxAppointDate){
                    if (appointDate< minAppointDate){
                        return false
                    }
                    if (appointDate > maxAppointDate){
                        return false
                    }
                }
                if (minAppointDate && !maxAppointDate){
                    if (appointDate< minAppointDate){
                        return false
                    }
                }
                if (!minAppointDate && maxAppointDate){
                    if (appointDate> maxAppointDate){
                        return false
                    }
                }

                if (!q){
                    return true
                }
            
                const name= String(appoint.patient.name ?? "").trim().toLowerCase();

                return name.includes(q)
            })
        }
    },

    methods:{
        onSearchInput(){
            clearTimeout(this.searchTimeout);
            this.searchTimeout= setTimeout(()=>{
                this.debounceSearch= this.search
            }, 500)
        },
        applyFilter(){
            this.debounceMinAppointDate= this.minAppointDate
            this.debounceMaxAppointDate=this.maxAppointDate
            this.debounceStatus= this.status
        },
        selectAll(){
            this.debounceMaxAppointDate= null
            this.debounceMinAppointDate= null
            this.debounceStatus= null
        },
        async setAvailabilityForPatient(status, doct_ava_id, shift){
            try{
                let req_body={}
                if (shift==="first_shift"){
                    req_body= {"first_shift":status}
                }else{
                    req_body={"sec_shift":status}
                }
                const res= await axios.patch(`http://127.0.0.1:5000/api/availabilityById/${doct_ava_id}`, JSON.stringify(req_body), {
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
        async cancelAppointment(id){
            try{
                const res= await axios.patch(`http://127.0.0.1:5000/api/appoint/${id}/cancel`,{}, {
                    "headers":{
                        "Content-Type":"application/json",
                        "Access-Control-Allow-Origin":"*",
                        "Authorization":`Bearer ${this.userStore.token}`
                    }
                })

                return res?.data
            }catch(e){
                alert(`Something went wrong during appointment cancelation! \n ${e}`)
            }
        },
        async askForDeleteAppoint(id, doctor_avail_id, shift){
            if (!confirm(`Do you want to delete an Appointment of id ${id}.`)) return

            const result= await this.cancelAppointment(id)

            if (result){
                const res1= await this.setAvailabilityForPatient("available", doctor_avail_id, shift)
                console.log(res1)
                if (res1){
                    location.reload()
                }else{
                    alert("Unable to update doctor availability!")
                }

            }
        },

        async updateTreat(id){
            try{
                const req_body={
                    status:true
                }

                const res= await axios.patch(`http://127.0.0.1:5000/api/treatment/${id}`, JSON.stringify(req_body) ,{
                    "headers":{
                    "Content-Type":"application/json", 
                    "Access-Control-Allow-Origin":"*", 
                    "Authorization":`Bearer ${this.userStore.token}`
                    }
                })
                const message = res?.data?.message ?? null
                alert(message)
                return message
            }catch(e){
                alert(`Unable to update a treatment! \n ${e}`)
            }
        },
        async forMarksAsCompleted(id){
            const res= await this.updateTreat(id)

            if (res){
                location.reload()
            }
        }
    },
    mounted(){

    }

}
</script>

<template>

   
    
    
    <div class="">
        <div class="d-flex mb-2 input-group">
            <span class="input-group-text bg-white"><i class="bi bi-search"></i></span>
            <div style="width: 50%;">
                <input v-model="search" @input="onSearchInput" id="registeredPatientInput" class="form-control" type="search" placeholder="Patient Name" aria-label="Search">
            </div>
            <div class="dropdown ms-1">
                <button type="button" class="btn btn-primary dropdown-toggle" data-bs-toggle="dropdown" aria-expanded="false" data-bs-auto-close="outside">
                    Filter
                </button>
                <form @submit.prevent="applyFilter" class="dropdown-menu p-4">
                    <div class="mb-3">
                        <button @click="selectAll" type="button">Select all</button>
                    </div>
                    <div class="mb-3">
                        <label for="min_appoint_date" class="form-label">Min Appoint date</label>
                        <input v-model="minAppointDate" type="date">
                    </div>
                    <div class="mb-3">
                        <label for="max_appoint_date" class="form-label">Max Appoint date</label>
                        <input v-model="maxAppointDate" type="date">
                    </div>
                    <div class="mb-3">
                        <label for="status" class="form-label">Status</label>
                        <input v-model="status" type="search">
                    </div>
                    <input type="submit" ></input>
                </form>
            </div>
        </div>
        <table class="table table-primary text-center table-bordered">
            <thead>
                <tr>
                    <th scope="col">S.No</th>
                    <th scope="col">Patient Name</th>
                    <th scope="col">Patient Message</th>
                    <th scope="col">Patient History</th>
                    <th>Date</th>
                    <th>Time</th>
                    <th class="text-info" scope="col">Action1</th>
                    <th class="text-info" scope="col">Action2</th>
                    <th class="text-danger" scope="col">Action3</th>
                </tr>
            </thead>
            <div v-if="!doctor" class="text-center my-4">
                <div class="spinner-border text-primary"></div>
            </div>
            <tbody v-else v-for="(appoint, index) in filteredAppoints" :key="appoint.id" class="table">
                <tr class="table-success">
                    <th scope="row">{{index+1}}</th>
                    <td>{{appoint.patient.name}}</td>
                    <td>{{appoint.patient_message}}</td>
                    <td><button @click="this.$router.push(`/patientHist/${appoint.patient_id}/doctor/${appoint.doctor_id}`)"
                                class="btn btn-success">Check</button></td>
                    <td>{{appoint.appointment_date}}</td>
                    <td>{{appoint.appointment_s_time}}-{{appoint.appointment_e_time}}</td>
                    <td v-if="appoint.status==='unchecked'"><button @click="this.$router.push(`/doctor/patientDiagnosis/${appoint.id}`)" class="btn btn-success">Do
                                Diagnosis</button>
                    </td>
                    <td v-else-if="appoint.status==='checked' && appoint.treatments[0].status===false"><button @click="this.$router.push(`/doctor/patientDiagnosis/${appoint.id}`)" class="btn btn-success">Update</button></td>
                    <td v-else class="text-danger">None</td>
                    <td v-if="appoint.status==='checked' && appoint.treatments[0].status===false"><button @click="forMarksAsCompleted(appoint?.treatments?.[0].id)" type="button" class="btn btn-success">Mark as complete</button></td>
                    <td v-else-if="appoint.status==='checked' && appoint.treatments[0].status===true" class="text-info text-center">completed</td>
                    <td v-else class="text-info text-center">Do diagnosis first!!</td>
                    <td v-if="appoint.status==='unchecked' || (appoint.status==='checked' && appoint.treatments[0].status===false)"><button @click="askForDeleteAppoint(appoint.id, appoint.doctor_avail_id, appoint.doctor_shift)" type="button"
                            class="btn btn-success">Concel</button></td>
                    <td v-else-if="appoint.status==='cancel'" class="text-danger">Canceled</td>
                    <td v-else class="text-danger">None</td>
                </tr>
            </tbody>
        </table>
    </div>



</template>