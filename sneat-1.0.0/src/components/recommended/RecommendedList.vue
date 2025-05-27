<template>
  <VContainer class="py-10">
    <VCard class="pa-6 mb-6" elevation="2">
      <VCardTitle class="text-h6 font-weight-bold mb-3">추천 상품 보기</VCardTitle>
      <VBtnToggle v-model="selectedType" class="mb-4" @change="fetchRecommended">
        <VBtn value="popular">인기순</VBtn>
        <VBtn value="highrate">고금리</VBtn>
        <VBtn value="bank">선호은행</VBtn>
        <VBtn value="custom">맞춤형</VBtn>
        <VBtn value="random">랜덤</VBtn>
      </VBtnToggle>

      <VTable density="compact">
        <thead>
          <tr>
            <th>금융회사명</th>
            <th>상품명</th>
            <th>가입방법</th>
            <th>비고</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="product in store.recommended" :key="product.id">
            <td>{{ product.kor_co_nm }}</td>
            <td>{{ product.fin_prdt_nm }}</td>
            <td>{{ product.join_way }}</td>
            <td>{{ product.etc_note || '-' }}</td>
          </tr>
        </tbody>
      </VTable>
    </VCard>
  </VContainer>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRecommendedStore } from '@/stores/recommended'

const store = useRecommendedStore()
const selectedType = ref('custom')

const fetchRecommended = () => {
  store.fetchRecommended(selectedType.value)
}

onMounted(() => {
  fetchRecommended()
})
</script>
