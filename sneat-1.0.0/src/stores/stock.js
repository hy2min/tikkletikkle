// 📁 stores/stock.js
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

const API_BASE = 'http://127.0.0.1:8000'

export const useStockStore = defineStore('stock', () => {
  const selectedCode = ref('005930')
  const searchText = ref('')
  const candles = ref([])
  const allCompanyOptions = ref([])

  const companyOptions = computed(() => {
    return searchText.value
      ? allCompanyOptions.value.filter(c => c.name.includes(searchText.value))
      : allCompanyOptions.value
  })

  const fetchCompanyList = async () => {
    const res = await fetch(`${API_BASE}/api/stock/companies/`)
    const data = await res.json()
    // KOSPI, KOSDAQ 제외 필터링
    allCompanyOptions.value = data.filter(c => c.code !== 'KOSPI' && c.code !== 'KOSDAQ')
  }

  const fetchCandles = async () => {
    candles.value = []
    const allData = []

    for (let page = 1; page <= 3; page++) {
      const res = await fetch(`${API_BASE}/api/stock/candles/?code=${selectedCode.value}&page=${page}`)
      const data = await res.json()
      allData.push(...data)
    }

    candles.value = allData.reverse()
  }

  return {
    selectedCode,
    searchText,
    candles,
    allCompanyOptions,
    companyOptions,
    fetchCompanyList,
    fetchCandles,
  }
})
