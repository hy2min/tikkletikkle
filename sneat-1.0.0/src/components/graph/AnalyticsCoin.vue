<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useBinanceStore } from '@/stores/binance'
import VueApexCharts from 'vue3-apexcharts'
import { useTheme } from 'vuetify'
import { hexToRgb } from '@layouts/utils'

const binance = useBinanceStore()
const currentTab = ref('1d')
const chartKey = ref(0)
const candles = computed(() => binance.candles)
const vuetifyTheme = useTheme()

const fetchTabData = async (interval) => {
  await binance.fetchCandles(interval, binance.selectedSymbol, 200)
  if (candles.value.length) {
    chartKey.value++
  }
}

onMounted(async () => {
  await binance.fetchTopBinanceCoins()
  await fetchTabData(currentTab.value)
})

watch(currentTab, fetchTabData)
watch(() => binance.selectedSymbol, () => fetchTabData(currentTab.value))
watch(() => vuetifyTheme.current.value.dark, () => chartKey.value++)

const chartConfig = computed(() => {
  const currentTheme = vuetifyTheme.current.value.colors
  const variableTheme = vuetifyTheme.current.value.variables
  const disabledTextColor = `rgba(${hexToRgb(String(currentTheme['on-surface']))},${variableTheme['disabled-opacity']})`
  const borderColor = `rgba(${hexToRgb(String(variableTheme['border-color']))},${variableTheme['border-opacity']})`

  return {
    chart: {
      parentHeightOffset: 0,
      toolbar: { show: false },
      animations: { enabled: true },
    },
    dataLabels: { enabled: false },
    stroke: {
      width: 3,
      curve: 'smooth',
    },
    grid: {
      strokeDashArray: 4.5,
      borderColor,
      padding: {
        left: 10,
        top: -20,
        right: 11,
        bottom: 7,
      },
    },
    fill: {
      type: 'gradient',
      gradient: {
        opacityTo: 0.25,
        opacityFrom: 0.5,
        stops: [0, 95, 100],
        shadeIntensity: 0.6,
        colorStops: [[
          { offset: 0, opacity: 0.4, color: currentTheme.primary },
          { offset: 100, opacity: 0.2, color: currentTheme.surface },
        ]],
      },
    },
    theme: {
      monochrome: {
        enabled: true,
        shadeTo: 'light',
        shadeIntensity: 1,
        color: currentTheme.primary,
      },
    },
    tooltip: {
      enabled: true,
      shared: false,
      custom: ({ series, seriesIndex, dataPointIndex }) => {
        const price = series[seriesIndex][dataPointIndex]
        const candle = candles.value[dataPointIndex]
        return `<div style="background:${currentTheme.primary};padding:10px;border-radius:6px;color:${currentTheme.surface};font-family:Public Sans;font-size:13px">
          <strong>${candle.time}</strong><br/>${binance.selectedSymbol}: <strong>${price}$</strong>
        </div>`
      },
    },
    xaxis: {
      categories: candles.value.map(c => c.time),
      axisTicks: { show: false },
      axisBorder: { show: false },
      labels: { show: false },
    },
    yaxis: {
      show: true,
      labels: {
        style: {
          fontSize: '14px',
          colors: [disabledTextColor],
          fontFamily: 'Public Sans',
        },
      },
    },
  }
})
</script>

<template>
<VRow>
  <VCol cols="12">
    <VCard>
      <VCardItem>
        <VSelect
          v-if="binance.coins.length"
          v-model="binance.selectedSymbol"
          :items="binance.coins.map(c => ({ ...c, label: `${c.name} (${c.symbol})` }))"
          item-title="label"
          item-value="symbol"
          label="코인 선택"
          density="comfortable"
          outlined
          class="pt-3 w-25"
        />
        <div class="py-3">
          <VTabs v-model="currentTab" class="v-tabs-pill">
            <VTab value="1m">1분</VTab>
            <VTab value="1h">1시간</VTab>
            <VTab value="1d">1일</VTab>
          </VTabs>
        </div>
      </VCardItem>

      <VCardText>
        <VueApexCharts
          v-if="candles.length"
          :key="chartKey"
          type="area"
          :height="400"
          :options="chartConfig"
          :series="[
            { name: binance.selectedSymbol, data: candles.map(c => c.price) },
          ]"
        />
      </VCardText>
    </VCard>
  </VCol>
</VRow>

</template>

<style scoped>
select {
  padding: 6px;
  border-radius: 4px;
  border: 1px solid #ccc;
}


</style>