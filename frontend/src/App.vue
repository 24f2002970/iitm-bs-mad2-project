<script>
import Nav from "@/components/Nav.vue"
import Footer from "@/components/Footer.vue";
import Login from "./pages/Login.vue";
import { mapStores } from "pinia";
import axios from "axios";
import { useUserStore } from "./stores/user";

  export default {
    components:{
      Nav,
      Footer
    },
  }



</script>

<template>  
  <Nav/>
  <router-view/>
  <Footer></Footer>
</template>

<style>
.footer{
  background-color: #d698f352
  }
</style>
