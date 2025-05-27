import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'
import { useAuthStore } from './auth'

export const useProfileStore = defineStore('profile', () => {
  const auth = useAuthStore()
  const profile = ref(null)
  const isLoading = ref(false)
  const error = ref(null)

  const API_URL = 'http://127.0.0.1:8000/api/accounts/profile/'


  const fetchProfile = async () => {
    isLoading.value = true
    try {
      const res = await axios.get(API_URL)
      profile.value = res.data
      console.log(profile.value);
      
    } catch (err) {
      error.value = err.response?.data || '프로필 불러오기 실패'
    } finally {
      isLoading.value = false
    }
  }

  const createProfile = async (formData) => {
    isLoading.value = true
    try {
      const res = await axios.post(API_URL, formData)
      profile.value = res.data
    } catch (err) {
      error.value = err.response?.data || '프로필 생성 실패'
    } finally {
      isLoading.value = false
    }
  }

  const updateProfile = async (formData) => {
    isLoading.value = true
    try {
      const res = await axios.put(API_URL, formData)
      profile.value = res.data
    } catch (err) {
      error.value = err.response?.data || '프로필 수정 실패'
    } finally {
      isLoading.value = false
    }
  }

  return {
    profile,
    isLoading,
    error,
    fetchProfile,
    createProfile,
    updateProfile
  }
})
