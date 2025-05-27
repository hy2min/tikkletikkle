// stores/saving.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useSavingStore = defineStore('saving', () => {
  const BASE_URL = 'http://127.0.0.1:8000/api'
  const savings = ref([])
  const selectedSaving = ref(null)

  const fetchSavings = () => {
    return axios({
      method: 'GET',
      url: `${BASE_URL}/savings/`
    })
    .then(res => {
      if (res.data.length === 0) {
        return axios({
          method: 'GET',
          url: `${BASE_URL}/savings/save/`
        }).then(()=>fetchSavings())
      } else {
        savings.value = res.data
      }
    })
    .catch(err => {
      console.log(err)
    })
  }

  const fetchSavingDetail = (fin_prdt_cd) => {
    return axios({
      method: 'GET',
      url: `${BASE_URL}/savings/${fin_prdt_cd}/`
    })
    .then(res => {
      selectedSaving.value = res.data
    })
    .catch(err => {
      console.log(err)
    })
  }

  const clearSelected = () => {
    selectedSaving.value = null
  }

  return {
    savings, selectedSaving,
    fetchSavings, fetchSavingDetail,
    clearSelected
  }
})
