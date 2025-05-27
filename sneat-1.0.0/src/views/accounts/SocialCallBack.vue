<script setup>
import { onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

onMounted(async () => {
  const token = new URLSearchParams(window.location.search).get('token')
  if (!token) {
    router.push('/login')
    return
  }

  axios.defaults.headers.common['Authorization'] = `Token ${token}`
  auth.token = token

  try {
    await auth.fetchUser()
    router.push('/')
  } catch (err) {
    console.error('사용자 정보 불러오기 실패:', err)
    router.push('/login')
  }
})
</script>

<template>
  <div class="d-flex justify-center align-center" style="height: 300px;">
    <VProgressCircular indeterminate color="primary" size="40" />
    <span class="ml-4">로그인 처리 중입니다...</span>
  </div>
</template>
