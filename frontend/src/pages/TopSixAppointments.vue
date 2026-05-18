<script>
import axios from 'axios';
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';

export default {
    data(){
        return{
            base_url: "http://127.0.0.1:5000/api",
            appoint_loading: false,
            top_6_appoints: [],
        }
    },
    methods:{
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

        await this.getTopAppoints()
    }


}

</script>

<template>
    <div v-if="appoint_loading" class="text-center">
        <div class="spinner-border text-primary"></div>
    </div>

    <div v-else class="row row-cols-2 row-cols-md-2 g-4">
        <div v-for="a in this.top_6_appoints" :key="a.id" class="col">
            <div class="appoint-card card mb-3" style="max-width: 18rem;">
                <div class="card-header bg-transparent"><span class="fw-semibold">Created At:</span> {{a.created_at}}</div>
                <div class="card-body text-success">
                    <p class="card-title fs-5 fw-semibold">{{ a.patient.name }} with {{ a.doctor.name }}</p>
                    <p class="card-title"><span class="fw-semibold">ID: </span> {{ a.id }} <span class="fw-semibold">Status: </span> {{ a.status }}</p>
                    <p class="card-title"><span class="fw-semibold">Time: </span>{{a.appointment_s_time}} - {{a.appointment_e_time}}</p>
                    <p class="card-title"><span class="fw-semibold">Date : </span>{{ a.appointment_date }}</p>
                </div>
                <div class="card-footer bg-transparent border-success">
                    <span class="fw-semibold">Updated At: </span>{{ a.updated_at }}
                </div>
            </div>
        </div>
    </div>


</template>

<style>
    .appoint-card{
        background: rgba(255, 208, 194, 0.15);
        border-radius: 1rem;
    }

    .appoint-card:hover{
        transform: translateY(-1px);
        box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
    }
</style>