// stores/deposit.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useDepositStore = defineStore('deposit', () => {
  const BASE_URL = 'http://127.0.0.1:8000/api'
  const deposits = ref([])
  const selectedDeposit = ref(null)

  const fetchDeposits = () => {
    return axios({
      method: 'GET',
      url: `${BASE_URL}/deposits/`
    })
    .then(res => {
      if (res.data.length === 0) {
        return axios({
          method: 'GET',
          url: `${BASE_URL}/deposits/save/`
        }).then(()=>fetchDeposits())
      } else{
        deposits.value = res.data
      }
    })
    .catch(err => {
      console.log(err.data)
    })
  }

  const fetchDepositDetail = (fin_prdt_cd) => {
      console.log('📦 fetchDepositDetail 요청 코드:', fin_prdt_cd)  // ✅ 로그 추가
    return axios({
      method: 'GET',
      url: `${BASE_URL}/deposits/${fin_prdt_cd}/`
    })
    .then(res => {
      selectedDeposit.value = res.data
    })
    .catch(err => {
      console.log(err.data)
    })
  }

  const clearSelected = () => {
    selectedDeposit.value = null
  }

  return {
    deposits, selectedDeposit,
    fetchDeposits, fetchDepositDetail,
    clearSelected
  }
})
