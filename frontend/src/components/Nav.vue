<script>

import AdminNav from './AdminNav.vue';
import DoctorNav from './DoctorNav.vue';
import PatientNav from './PatientNav.vue';
import PublicNav from './PublicNav.vue';

export default {
  computed:{
    currentHeader(){
      const layout= this.$route.meta.layout

      switch(layout){
        case "admin_page":
          return AdminNav
        
        case "doctor_page":
          return DoctorNav
        
        case "patient_page":
          return PatientNav 

        case "public":
          return PublicNav

        // default

      }
    }
  }
}
</script>


<template>
  <component :is="currentHeader" />
</template>


