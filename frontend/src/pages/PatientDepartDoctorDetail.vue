<script>
import { useUserStore } from '@/stores/user';
import axios from 'axios';
import { mapStores } from 'pinia';
    export default {
        data(){
            return {
                doctor:""
            }
        },
        props:{
            dept_doctor_id:Number
        },
        emits:["search-detail"],
        methods:{
            async getDoctor(){
                try{
                    const res= await axios.get(`http://127.0.0.1:5000/api/doctor/${this.dept_doctor_id}`, {
                        "headers":{
                            "Content-Type":"application/json",
                            "Access-Control-Allow-Origin":"*",
                            "Authorization":`Bearer ${this.userStore.token}`
                        }
                    })
                    this.doctor= res?.data ?? ""
                }catch(e){
                    alert(`Unable to fetch doctor information! \n ${e}`)
                }
            },
            sendDoctorIdForSearchAvail(id){
                this.$emit("search-detail", {"doctor_id_for_check_avail":id})
            }
        },
        computed:{
            ...mapStores(useUserStore)
        },
        mounted(){
            this.getDoctor()
        }
    }

</script>

<template>
    <div class="card doctor-card mb-3" style="max-width: 540px;">
        <div class="row g-0">
            <div class="col-md-4">
            <img src="..." class="img-fluid rounded-start" alt="...">
            </div>
            <div class="col-md-8">
            <div class="card-body">
                <h5 class="card-title">{{doctor.name}}</h5>
                <p class="card-text">{{doctor.about}}</p>
                <p class="card-text"><span><strong>Experience :</strong>&nbsp;<span>{{doctor.experience}}</span></span></p>
                <p class="card-text"><span><strong>Department :</strong>&nbsp;<span>{{doctor.department?.dept_name}}</span></span></p>
                <p class="card-text">{{doctor.department?.description}}</p>
                <p class="card-text"><span><strong>Specialization :</strong>&nbsp;<span>{{doctor.specialization}}</span></span></p>
                <p class="card-text"><span><strong>rating :</strong>&nbsp;<span>{{doctor.rating}}</span></span></p>
                <small class="text-body-secondary"><button @click="sendDoctorIdForSearchAvail(doctor.id)" class="btn btn-success">Check Availability</button></small>
            </div>
            </div>
        </div>
    </div>

</template>

<style>

.doctor-card{
    background: rgba(255, 208, 194, 0.15);
    border-radius: 1rem;
}

.doctor-card:hover{
    transform: translateY(-1px);
    box-shadow: 0px 1px 4px rgba(0, 0, 0, 0.2);
}
</style>