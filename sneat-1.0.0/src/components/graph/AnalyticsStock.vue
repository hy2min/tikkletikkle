<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useStockStore } from '@/stores/stock'
import VueApexCharts from 'vue3-apexcharts'
import { useTheme } from 'vuetify'
import { hexToRgb } from '@layouts/utils'

const stock = useStockStore()
const chartKey = ref(0)
const vuetifyTheme = useTheme()

const candles = computed(() => stock.candles)
const currentCompany = computed(() => stock.companyOptions.find(c => c.code === stock.selectedCode))
const currentPrice = computed(() => candles.value.length ? candles.value[candles.value.length - 1].close : null)

const fetchAndUpdate = async () => {
  if (!stock.selectedCode) return
  await stock.fetchCandles()
  if (stock.candles.length) {
    chartKey.value++
  }
}

onMounted(async () => {
  await stock.fetchCompanyList()
  if (!stock.selectedCode && stock.companyOptions.length) {
    stock.selectedCode = stock.companyOptions[0].code
  }
  await fetchAndUpdate()
})

watch(
  () => stock.selectedCode,
  async val => {
    if (val) await fetchAndUpdate()
  }
)

watch(() => vuetifyTheme.current.value.dark, () => {
  chartKey.value++
})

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
          {
            offset: 0,
            opacity: 0.4,
            color: currentTheme.primary,
          },
          {
            offset: 100,
            opacity: 0.2,
            color: currentTheme.surface,
          },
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
          <strong>${candle.date}</strong><br/>가격: <strong>${price.toLocaleString()}₩</strong>
        </div>`
      },
    },
    xaxis: {
      categories: candles.value.map(c => c.date),
      axisTicks: { show: false },
      axisBorder: { show: false },
      labels: {
        show: false,
      },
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
  <VCard>
    <VCardItem>

        <VSelect
          v-if="stock.companyOptions.length"
          v-model="stock.selectedCode"
          :items="stock.companyOptions"
          item-title="name"
          item-value="code"
          label="종목 선택"
          dense
          outlined
          class="pt-3 w-25"
        />

    </VCardItem>

    <VCardText>
      <div v-if="currentCompany" class="pb-3">
        <h4>{{ currentCompany.name }} <span v-if="currentPrice">({{ currentPrice.toLocaleString() }}₩)</span></h4>
      </div>

      <VueApexCharts
        v-if="candles.length"
        :key="chartKey"
        type="area"
        :height="241"
        :options="chartConfig"
        :series="[{ name: stock.selectedCode, data: candles.map(c => c.close) }]"
      />
      <div v-else class="text-gray-400">데이터를 불러오는 중입니다.</div>
    </VCardText>
  </VCard>
</template>

<style scoped>
select {
  padding: 6px;
  border-radius: 4px;
  border: 1px solid #ccc;
}
</style>
