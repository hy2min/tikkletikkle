<template>
  <v-row>
    <v-col
      v-for="product in items"
      :key="product.id"
      cols="12"
    
    >
      <router-link :to="`/deposit/${product.fin_prdt_cd}`" style="text-decoration: none;">
        <v-card class="pa-4 hover elevation-2">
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
      </router-link>
    </v-col>
  </v-row>
</template>

<script setup>

defineProps({
  items: Array
})
</script>
