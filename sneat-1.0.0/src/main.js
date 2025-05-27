/* eslint-disable import/order */
//import '@/@iconify/icons-bundle'
import App from '@/App.vue'
import vuetify from '@/plugins/vuetify'
import { loadFonts } from '@/plugins/webfontloader'
import router from '@/router'
import '@core/scss/template/index.scss'
import '@layouts/styles/index.scss'
import '@styles/styles.scss'
import { createPinia } from 'pinia'
import { createApp } from 'vue'
import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'

// Create Pinia 인스턴스
const pinia = createPinia()
pinia.use(piniaPluginPersistedstate)



loadFonts()


// Create vue app
const app = createApp(App)


// Use plugins
app.use(vuetify)
app.use(router)
app.use(pinia)
// Mount vue app

import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

// 앱 시작 시 자동 인증 헤더 설정
const auth = useAuthStore()

if (auth.token) {
  axios.defaults.headers.common['Authorization'] = `Token ${auth.token}`
}

app.mount('#app')