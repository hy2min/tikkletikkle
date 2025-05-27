<script setup>
import { useTheme } from 'vuetify'
import { hexToRgb } from '@layouts/utils'
import Default from '@/layouts/default.vue'
const { global } = useTheme()
</script>

<template>
  <VApp :style="`--v-global-theme-primary: ${hexToRgb(global.current.value.colors.primary)}`">
    <Default/>
  </VApp>
</template>
