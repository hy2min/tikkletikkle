// 📁 src/components/recommend/RecommendCard.vue
<template>
  <router-link :to="`/deposit/${product.fin_prdt_cd}`">
  <VCard class="pa-4" elevation="4">
    <VCardTitle class="font-weight-bold">{{ product.fin_prdt_nm }}</VCardTitle>
    <VCardSubtitle>{{ product.kor_co_nm }}</VCardSubtitle>
    <VCardText class="text-body-2 mt-2">
      <div>가입 방법: {{ product.join_way }}</div>
      <div class="mt-2">비고: {{ product.etc_note || '없음' }}</div>
    </VCardText>
  </VCard>
  </router-link>
</template>

<script setup>


const props = defineProps({
  product: Object
})

</script>
