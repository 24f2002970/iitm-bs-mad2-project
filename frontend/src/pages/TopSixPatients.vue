<script>
import axios from 'axios';
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';

export default {
    data(){
        return{
            base_url: "http://127.0.0.1:5000/api",
            patient_loading: false,
            top_6_patients: [],
        }
    },
    methods:{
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

    },
    computed:{
        ...mapStores(useUserStore)
    },
    async mounted(){
        if (!this.userStore.isAdmin){
            alert("Only admin can login!")
            this.$router.push("/login")
            return
        }

        await this.getTopPatients()
    }


}

</script>

<template>
    <div v-if="this.patient_loading" class="text-center my-4">
        <div class="spinner-border text-primary"></div>
    </div>    

    <div v-else class="row row-cols-2 row-cols-md-2 g-4"> <!--It means for below medium screen in each row number of columns will 3 and for device whose screen is medium or above there will be 2 col in each row-->
        <div v-for="p in this.top_6_patients" :key="p.id" class="col">
            <div class="patient-card card mb-3" style="max-width: 18rem;">
                <div class="card-header bg-transparent"><span class="fw-semibold">Created At:</span> {{p.created_at}}</div>
                <div class="card-body text-success">
                    <p class="card-title fs-5 fw-semibold">ID: {{ p.id }} | {{ p.name }}</p>
                </div>
                <div class="card-footer bg-transparent border-success">
                    <span class="fw-semibold">Updated At: </span>{{ p.updated_at }}
                </div>
            </div>
        </div>
    </div>

</template>

<style>
    .patient-card{
        background: rgba(255, 208, 194, 0.15);

        border-radius: 1rem;
  
    }

    .patient-card:hover{
        transform: translateY(-1px);
        box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
    }

</style>