import { defineStore } from 'pinia'
import axios from 'axios'
import { ref } from 'vue'


axios.interceptors.request.use(config => {
  if (config.url.includes('binance.com')) {
    delete config.headers.Authorization
  }
  return config
}, error => Promise.reject(error))


export const useBinanceStore = defineStore('binance', () => {
  const candles = ref([])
  const loading = ref(false)
  const coins = ref([])
  const selectedSymbol = ref('BTCUSDT')

  const fetchTopBinanceCoins = async () => {
    const res = await axios.get('https://api.binance.com/api/v3/ticker/24hr', {
      headers: {}  // ✅ Authorization 헤더 제거됨
    })
    const usdtPairs = res.data
      .filter(ticker => ticker.symbol.endsWith('USDT') && !ticker.symbol.includes('UP') && !ticker.symbol.includes('DOWN'))
      .sort((a, b) => parseFloat(b.quoteVolume) - parseFloat(a.quoteVolume))

    coins.value = usdtPairs.slice(0, 30).map(ticker => ({
  symbol: ticker.symbol,
  name: ticker.symbol.replace('USDT', '') // e.g., BTCUSDT → BTC
}))
  }

  const fetchCandles = async (interval = '1d', symbol = 'BTCUSDT', limit = 100) => {
    loading.value = true
    try {
      const response = await axios.get('https://api.binance.com/api/v3/klines', {
        params: {
          symbol,
          interval,
          limit,
        },
        headers: {} ,
      })

      candles.value = response.data.map(entry => ({
        time: new Date(entry[0]).toLocaleString('ko-KR', {
          year: 'numeric',
          month: '2-digit',
          day: '2-digit',
          hour: '2-digit',
          minute: '2-digit',
        }),
        price: parseFloat(entry[4]),
      }))
    } catch (err) {
      console.error('Binance 시세 불러오기 실패:', err)
    } finally {
      loading.value = false
    }
  }

  return {
    candles,
    loading,
    coins,
    selectedSymbol,
    fetchTopBinanceCoins,
    fetchCandles,
  }
})
