<script>
import axios from 'axios';
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';

export default {
    data(){
        return{
            base_url: "http://127.0.0.1:5000/api",
            top_6_doctors: [],
            doct_loading: false,
        }
    },
    methods:{
        doctorEdit(id){
        if (id){
            this.$router.push(`/addEditDoctor/${id}`)
        }else{
            this.$router.push(`/addEditDoctor`)
        }
        },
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

        await this.getTopDoctors()
    }


}

</script>

<template>

    <div v-if="doct_loading" class="text-center">
        <div class="spinner-border text-primary"></div>
    </div>

    <div v-else class="row row-cols-2 row-cols-md-2 g-4">
        <div v-for="doct in this.top_6_doctors" :key="doct.id" class="col">
            <div class="doctor-card card mb-3" style="max-width: 18rem;">
                <div class="card-header bg-transparent"><span class="fw-semibold">Created At:</span> {{doct.created_at}}</div>
                <div class="card-body text-success">
                    <p class="card-title fs-5 fw-semibold">ID: {{ doct.id }} | {{ doct.name }}</p>
                    <p class="card-title"><span class="fw-semibold">Depart : </span>{{ doct.department.dept_name }}</p>
                    <p class="card-text"><span class="fw-semibold">Exp : </span>{{doct.experience }}</p>
                </div>
                <div class="card-footer bg-transparent border-success">
                    <span class="fw-semibold">Updated At: </span>{{ doct.updated_at }}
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
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
}
</style>