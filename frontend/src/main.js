import { createApp } from 'vue'
import App from './App.vue'
import { createPinia } from "pinia"
import { router } from './router/index.js'
import * as bootstrap from 'bootstrap'

import {
    Chart as ChartJS,
    Title,
    Tooltip,
    Legend,
    BarElement,
    CategoryScale,
    LinearScale,
    PointElement
} from "chart.js"


// Register chart components
ChartJS.register(
    Title,
    Tooltip,
    Legend,
    BarElement,
    CategoryScale,
    LinearScale,
    PointElement
)

const pinia = createPinia()
const app = createApp(App)

app.use(pinia)
app.use(router)
app.mount('#app')
