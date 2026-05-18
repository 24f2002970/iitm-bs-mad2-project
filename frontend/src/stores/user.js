import axios from "axios";
import { defineStore } from "pinia";


export const useUserStore = defineStore("user", {
  state: () => ({
    token: localStorage.getItem("token") || null,
    user: (() => {
      try {
        const raw = localStorage.getItem("user");
        return raw ? JSON.parse(raw) : null;
      } catch (e) {
        console.warn("Failed to parser stored user", e)
        return null
      }
    })(),
    doctor_id: null,
    patient_id: null
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    role: (state) => (state.user && state.user.role ? state.user.role : null),
    isAdmin: (state) => state.user?.role === "admin"
  },

  actions: {
    setToken(token) {
      this.token = token;
      if (token) {
        localStorage.setItem("token", token);
      } else {
        localStorage.removeItem("token")
      }
    },
    setUser(user) {
      this.user = user
      if (user) {
        try {
          localStorage.setItem("user", JSON.stringify(user))
        } catch (e) {
          console.warn("Faild to serialize user for storage", e)
        }
      } else {
        localStorage.removeItem('user')
      }
    },
    setRoleId(id) {
      if (id) {
        if (this.user?.role === 'patient') {
          localStorage.setItem("patient_id", id)
        } else {
          localStorage.setItem("doctor_id", id)
        }
      } else {
        localStorage.removeItem("doctor_id")
        localStorage.removeItem("patient_id")
      }
    },

    logout() {
      this.setToken(null)
      this.setUser(null)
      this.setRoleId(null)
    },


  }
})