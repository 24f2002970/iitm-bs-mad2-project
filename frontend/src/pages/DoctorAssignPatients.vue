<script>
import { capitalize } from 'vue';

    export default {
        data(){
            return {
                search:null,
                searchTimeOut:null,
                minAppointDate:null,
                maxAppointDate:null,
                ageRange:null,
                status:null,
                debounceSearch:null,
                debounceMinAppointDate:null,
                debounceMaxAppointDate:null,
                debounceAgeRange:null,
                debounceStatus:null
                

            }
        },
        props:{
            doctor:Object
        },
        computed:{
            assignedPatients(){
                const q= this.debounceSearch? String(this.debounceSearch).trim().toLowerCase() :null
                const minAppointDate= this.debounceMinAppointDate? new Date(this.debounceMinAppointDate): null
                const maxAppointDate= this.debounceMaxAppointDate? new Date(this.debounceMaxAppointDate):null 
                const ageLimit= this.debounceAgeRange? Number(this.debounceAgeRange) : null 
                const status= this.debounceStatus? String(this.debounceStatus).trim().toLowerCase():null

                return this.doctor.appointments.filter((appoint)=>{
                    if (ageLimit && appoint.patient.age> ageLimit){
                        return false
                    }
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
                    const id= String(appoint.patient.id ?? "").trim()

                    return  id.includes(q) || name.includes(q)
                })
            }
        },
        methods:{
            onSearchInput(){
                clearTimeout(this.searchTimeOut); //this is called debouncing
                this.searchTimeOut= setTimeout(()=>{
                    this.debounceSearch= this.search
                }, 500)
            },
            applyFilter(){
                this.debounceAgeRange= this.ageRange
                this.debounceMaxAppointDate= this.maxAppointDate
                this.debounceMinAppointDate= this.minAppointDate
                this.debounceStatus= this.status
            },
            selectAll(){
                this.debounceAgeRange= null
                this.debounceMaxAppointDate= null
                this.debounceMinAppointDate= null
                this.debounceStatus= null
            }
        }
    }
</script>

<template>
    <div class="container-fluid">
        <div class="row mb-3">
            <div class="d-flex input-group">
                <span class="input-group-text bg-white"><i class="bi bi-search"></i></span>
                <div style="width: 50%;">
                    <input v-model="search" @input="onSearchInput" id="registeredPatientInput" class="form-control" type="search" placeholder="Eg: Patient Name" aria-label="Search">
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
                            <label for="age_range">Age range</label>
                            <input v-model.number="ageRange" type="range" min="0" max="150">
                            <span>{{ ageRange }}</span>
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
                    <!-- <button @click="getPatientDownloadInfo" class="btn input-group-text bg-white">
                        <span v-if="csvFileDownloadLoader===false"><i class="bi bi-download"></i></span>
                        <div v-else class="text-center">
                            <div class="spinner-border text-primary"></div>
                        </div>
                    </button>   -->
                </div>
            </div>
        </div>
        <div class="row row-cols-3 row-cols-md-5">
            <div v-if="doctor" v-for="appoint in assignedPatients" :key="appoint.id" class="card patient-card" style="max-width: 18rem;">
                <div class="card-body">
                    <h5 class="card-title text-success fw-bold">{{ appoint.patient.name }}</h5>

                    <p class="card-text small mb-3 d-flex flex-column align-items-start">
                        <span class="text-start"><strong>ID:</strong> {{ appoint.patient_id }}</span>
                        <span class="text-start"><strong>AGE:</strong> {{ appoint.patient.age }} </span>
                        <span class="text-start"><strong>STATUS:</strong> {{ appoint.status }}</span>
                        <span class="text-start"><strong>APPOINT:</strong> {{appoint.appointment_date}}</span>
                    </p>
                    <!-- Action links -->
                    <div class="card-footer">
                        <small>
                            <RouterLink :to="`/patientHist/${appoint.patient.id}/doctor/${appoint.doctor.id}`" class="btn btn-success m-1">Patient History</RouterLink>
                        </small>
                    </div>
                </div>
            </div>
            <div v-else class="text-center">
                <div class="spinner-border text-primary"></div>
            </div>
        </div>
    </div>
</template>

<style>
.patient-card{
    background: rgba(255, 208, 194, 0.15);
    border-radius: 1rem;

.patient-card:hover{
    transform: translateY(-1px);
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
}
}
</style>