<script>
import PublicFooter from './PublicFooter.vue';

 export default {
  computed:{
    currectFooter(){
      const layout= this.$route.meta.layout
      switch(layout){
        case "admin_page":
          return PublicFooter
        case "doctor_page":
          return PublicFooter
        case "patient_page":
          return PublicFooter
        case "public":
          return PublicFooter
      }

    }

  }
 }

</script>

<template>
  <component :is="currectFooter"/>
</template>

