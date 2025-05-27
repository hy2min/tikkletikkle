// src/stores/auth.js
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(null)
  const isAuthenticated = ref(false)
  const user = ref(null)
  const BASE_URL = 'http://127.0.0.1:8000'
  const router = useRouter()

  const usernameExists = ref(false)
  const nicknameExists = ref(false)

  const fetchUser = async () => {
    try {
      const res = await axios.get(`${BASE_URL}/dj-rest-auth/user/`)
      user.value = res.data
      isAuthenticated.value = true
    } catch (err) {
      console.error('유저 정보 불러오기 실패:', err)
      logout()
    }
  }

  const login = async ({ username, password }) => {
    try {
      const res = await axios.post(`${BASE_URL}/dj-rest-auth/login/`, {
        username,
        password,
      })
      token.value = res.data.key
      axios.defaults.headers.common['Authorization'] = `Token ${token.value}`
      await fetchUser()
      alert('로그인 성공!')
      router.push('/')
    } catch (err) {
      alert('로그인 실패: ' + '아이디/비밀번호를 확인하세요.')
    }
  }

  const signup = async ({ username, password1, password2, nickname }) => {
    try {
     
      const res = await axios.post(`${BASE_URL}/dj-rest-auth/registration/`, {
        username,
        password1,
        password2,
        nickname,
      })
      
      token.value = res.data.key
      
      axios.defaults.headers.common['Authorization'] = `Token ${token.value}`
    
      await fetchUser()
     
      alert('회원가입 성공!')
      router.push('/')
    } catch (err) {
      alert('회원가입 실패: ' + JSON.stringify(err.response.data))
    }
  }

  const logout = async () => {
    try {
      await axios.post(`${BASE_URL}/dj-rest-auth/logout/`)
      
    } catch (err) {
      console.warn('서버 로그아웃 실패:', err)
    }
    token.value = null
    user.value = null
    isAuthenticated.value = false
    delete axios.defaults.headers.common['Authorization']
    router.push('/')
  }

 const checkUsername = async (username) => {
  if (!username) return
  const res = await axios.get(`${BASE_URL}/api/accounts/check-username/?username=${username}`)
  usernameExists.value = res.data.exists
}

const checkNickname = async (nickname) => {
  if (!nickname) return
  const res = await axios.get(`${BASE_URL}/api/accounts/check-nickname/?nickname=${nickname}`)
  nicknameExists.value = res.data.exists
}

  const updateNickname = async (newNickname) => {
  try {
    const response = await axios.put(`${BASE_URL}/api/accounts/change-nickname/`, {
      nickname: newNickname,
    })
    user.value.nickname = response.data.nickname
    nicknameExists.value = false
  } catch (err) {
    console.error('닉네임 수정 실패:', err)
    throw err
  }
}

  return {
    token,
    isAuthenticated,
    user,
    nicknameExists,
    usernameExists,
    login,
    signup,
    logout,
    fetchUser,
    checkUsername,
    checkNickname,
    updateNickname
  }
}, {
  persist: true,
})
