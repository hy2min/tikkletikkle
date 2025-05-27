<template>
  <v-row>
    <v-col
      v-for="product in items"
      :key="product.fin_prdt_cd"
      cols="12"
    >
      <v-card
        class="pa-4 hover elevation-2"
        style="cursor: pointer;"
        @click="goToDetail(product.fin_prdt_cd)"
      >
        <v-card-title class="text-subtitle-1 font-weight-bold">
          {{ product.kor_co_nm }}
        </v-card-title>
        <v-card-subtitle class="mb-2">
          {{ product.fin_prdt_nm }}
        </v-card-subtitle>
        <v-card-text class="text-body-2">
          <ul class="ma-0 pa-0" style="list-style: none;">
            <li><strong>가입 방법:</strong> {{ product.join_way || '정보 없음' }}</li>
            <li><strong>우대 조건:</strong> {{ product.spcl_cnd || '정보 없음' }}</li>
            <li><strong>기타:</strong> {{ product.etc_note || '정보 없음' }}</li>
          </ul>
        </v-card-text>
      </v-card>
    </v-col>
  </v-row>
</template>

<script setup>
import { useRouter } from 'vue-router'

defineProps({
  items: Array
})

const router = useRouter()

const goToDetail = (finPrdtCd) => {
  router.push(`/saving/${finPrdtCd}`)
}
</script>
