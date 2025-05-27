<script setup>
import { useTheme } from 'vuetify'

const { global } = useTheme()

const authProviders = [
  {
    icon: 'bxl-github',
    color: '#272727',
    colorInDark: '#fff',
    url: '/accounts/github/login/',
  },
  {
    icon: 'bxl-google',
    color: '#db4437',
    colorInDark: '#db4437',
    url: '/accounts/google/login/',
  },
]

const loginWith = (url) => {
  window.location.href = url
}
</script>

<template>
  <VBtn
    v-for="provider in authProviders"
    :key="provider.icon"
    :icon="provider.icon"
    variant="text"
    :color="global.name.value === 'dark' ? provider.colorInDark : provider.color"
    @click="loginWith(provider.url)"
  />
</template>