<template>
  <VContainer class="py-10">
    <VCard class="pa-6 mb-6" elevation="2">
      <VCardTitle class="text-h5 font-weight-bold mb-4 text-center">
        💡 추천 상품 보기
      </VCardTitle>

      <!-- 버튼 그룹: 크기 조정 + 선택 안 된 상태 허용 -->
      <div class="d-flex justify-center flex-wrap gap-2 mb-6">
        <VBtn
          v-for="type in ['highrate', 'bank', 'random']"
          :key="type"
          :color="selectedType === type ? 'primary' : 'grey-lighten-3'"
          class="text-subtitle-1 font-weight-medium py-2 px-4"
          @click="onSelect(type)"
        >
          {{ labelMap[type] }}
        </VBtn>
      </div>

      <!-- 추천 상품 카드: 한 줄에 하나 -->
      <VRow v-if="recommended.length" class="mt-4" justify="center">
        <VCol
          v-for="product in recommended"
          :key="product.id"
          cols="12"
        >
          <VCard elevation="3" class="pa-4 mb-4">
            <VCardTitle class="font-weight-bold">
              {{ product.fin_prdt_nm }}
            </VCardTitle>
            <VCardSubtitle class="text-grey-darken-1">
              {{ product.kor_co_nm }}
            </VCardSubtitle>
            <VCardText class="text-body-2 mt-2">
              <div><strong>가입 방법:</strong> {{ product.join_way }}</div>
              <div class="mt-2"><strong>비고:</strong> {{ product.etc_note || '-' }}</div>
            </VCardText>
          </VCard>
        </VCol>
      </VRow>

      <!-- 선택 전 안내 -->
      <p v-if="!selectedType" class="text-center text-grey mt-6">
        추천 조건을 선택해주세요.
      </p>

      <!-- 데이터 없음 -->
      <p v-if="selectedType && !recommended.length" class="text-center text-grey mt-6">
        추천 결과가 없습니다.
      </p>
    </VCard>
  </VContainer>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const selectedType = ref(null)
const recommended = ref([])

const labelMap = {
  highrate: '고금리',
  bank: '선호은행',
  random: '랜덤'
}

const onSelect = async (type) => {
  selectedType.value = type
  try {
    const res = await axios.get(`http://localhost:8000/api/recommend/?type=${type}`)
    recommended.value = res.data
  } catch (err) {
    console.error('추천 상품 불러오기 실패:', err)
    recommended.value = []
  }
}
</script>
