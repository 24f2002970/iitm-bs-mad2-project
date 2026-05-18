<script>
import { useUserStore } from '@/stores/user';
import { mapStores } from 'pinia';

export default {
  data(){
    return {
    }
  },
  methods:{
    logout(){
      this.userStore.logout()
      this.$router.push("/")
    }
  },
  computed:{
    ...mapStores(useUserStore)
  }
}
</script>


<template>
  <nav class="navbar bg-primary-subtle bg-opacity-10 navbar-slick navbar-expand-lg navbar-dark py-2" data-navbar-dark-on-scroll="data-navbar-dark-on-scroll">
    <div class="d-flex flex-wrap ms-4">
      <RouterLink class="navbar-brand d-flex justify-content-center align-items-center py-3" to="/">
        <img src="/logo.png" alt="Logo" width="40" height="40"
          class="d-inline-block align-text-top">
        <span class="ms-1 text-success">MEDICAL CARE</span>
        <span class="text-success fs-4 ms-3">HMS</span>
      </RouterLink>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavDropdown"
        aria-controls="navbarNavDropdown" aria-expanded="false" aria-label="Toggle navigation">
        <span class="text-success border border-2 p-2 rounded-3 material-symbols-outlined">
          Menu
        </span>
      </button>
      <div class="collapse navbar-collapse ms-5" id="navbarNavDropdown">
        <ul class="navbar-nav gap-4">
          <li class="nav-item bg-light-subtle rounded-3">
            <RouterLink class="nav-link active" aria-current="page" to="/addEditDoctor"><div class="d-flex align-items-center fs-5"><span class="text-success pe-1">Add Doctor</span><i class="text-info bi bi-person-plus"></i></div></RouterLink>
          </li>
          <li class="nav-item bg-light-subtle rounded-3">
            <button class="nav-link active btn" @click  ="logout()"><div class="d-flex align-items-center fs-5"><span class="text-success pe-1">Logout</span><i class="text-info bi bi-box-arrow-right"></i></div></button>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>