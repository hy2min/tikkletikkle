import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useBankMapStore = defineStore('bankMap', () => {
  const API_KEY = import.meta.env.VITE_KAKAO_MAP_API_KEY
  const sido = ref('')
  const sigungu = ref('')
  const bank = ref('')
  const mapData = ref({ mapInfo: [], bankInfo: [] })

  const setData = (data) => {
    mapData.value = data
    if (data.mapInfo.length) sido.value = data.mapInfo[0].name
    if (data.mapInfo[0]?.countries?.length) sigungu.value = data.mapInfo[0].countries[0]
    if (data.bankInfo.length) bank.value = data.bankInfo[0]
  }

  return { sido, sigungu, bank, mapData, setData, API_KEY }
})
