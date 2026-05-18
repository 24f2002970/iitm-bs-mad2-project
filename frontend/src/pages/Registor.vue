<script>
    import axios from 'axios';
    import { useUserStore } from '@/stores/user';

    export default {
        data(){
            return {
                register_body:{
                    username:"",
                    password:"",
                    email:""
                },
                confirm_pass_error:"",
                confirm_password:""
            }
        },

        methods:{
            async getRegistored(){
                try{
                    const res= await axios.post("http://127.0.0.1:5000/api/auth/register", JSON.stringify(this.register_body), {
                        "headers":{
                            "Content-Type":"application/json",
                            "Access-Control-Allow-Origin":"*",
                            "Authorization":`Bearer ${this.userStore.token}`
                        }
                    })
                    console.log(res);
                    const access_token= res.data && res.data.access_token ? res.data.access_token: null 
                    if (!access_token){
                        alert("Register api now sending user token!")
                        this.$router.push("/register")
                    }else{
                        alert("Successfully register!, Now you can login!")
                        this.$router.push("/login")
                    }


                }catch(e){
                    alert("Something went wrong, Please try again!")
                }
            },
        },
        watch:{
            confirm_password(newVal){
                if (!newVal){
                    this.confirm_pass_error=""
                }else if (!this.register_body.password){
                    this.confirm_pass_error= "Please first fill the password!"
                } else if (newVal!== this.register_body.password){
                    this.confirm_pass_error="Password is not matching!"
                }else{
                    this.confirm_pass_error=""
                }
            }
        },

        computed:{
            userStore(){
                return useUserStore()
            }
        }
    }
</script>

<template>
    <section class="register-section">
        <div class="container mt-5">
            <div class="row align-items-center justify-content-center">
                <div class="col-md-6 col-lg-4 bg-info bg-opacity-50 border border-info border-opacity-75 rounded-3 shadow">
                    <div>
                        <RouterLink to="/" class="fs-5"><i class="bi bi-x-lg"></i></RouterLink>
                        <div class="img-cover d-flex justify-content-center">
                            <img src="/logo.png" alt="log_img" width="75px" height="75px">
                        </div>
                        <p class="text-center fs-3 my-0">MEDICAL CARE</p>
                        <p class="text-center mb-2 fst-italic fs-5">innovative</p>
                        <p>{{ confirm_pass_error }}</p>
                        <form class="login-form px-3" @submit.prevent="getRegistored">
                            <div class="form-group mb-3">
                                <div class="icon d-flex align-items-center justify-content-center">
                                    <span class="icon-group-text me-1"><i class="bi bi-person-lines-fill"></i></span>
                                    <input v-model="register_body.username" type="text" class="form-control" placeholder="Username"
                                        required>
                                </div>
                            </div>
                            <div class="form-group mb-3">
                                <div class="icon d-flex align-items-center justify-content-center">
                                    <span class="icon-group-text me-1"><i class="bi bi-envelope-fill"></i></span>
                                    <input v-model="register_body.email" type="email" class="form-control" placeholder="Email"
                                        required>
                                </div>
                            </div>
                            <div class="form-group mb-3">
                                <div class="icon d-flex align-items-center justify-content-center">
                                    <span class="icon-group-text me-1"><i class="bi bi-shield-lock-fill"></i></span>
                                    <input v-model="register_body.password" @input="checkConfirmPass" type="password" class="form-control" placeholder="Password"
                                        required>
                                </div>
                            </div>
                            <div class="form-group d-flex align-items-center justify-content-center mb-5">
                                <span class="fs-5 fw-semibold"><i class="bi bi-arrow-repeat"></i></span>
                                <input v-model="confirm_password" type="password" class="form-control"
                                    placeholder="Confirm Password">
                            </div>
                            <div class="form-group">
                                <div class="btn-login mb-1">
                                    <button type="submit"
                                        class="btn form-control btn-primary rounded submit px-1">Register</button>
                                </div>
                            </div>
                        </form>
                        <div class="w-100 text-center mt-4 mb-2 text">
                            <p class="mb-0">Already has a account?</p>
                            <RouterLink to="/login">Login</RouterLink>
                        </div>

                    </div>
                </div>
            </div>
        </div>
    </section>
</template>

<style>
</style>