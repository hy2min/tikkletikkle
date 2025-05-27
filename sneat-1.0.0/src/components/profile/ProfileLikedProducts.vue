<!-- ProfileLikedProducts.vue -->
<template>
  <div>
    <h3 class="text-h6 font-weight-bold mb-2">💙 내가 찜한 예금 상품</h3>
    <v-row>
      <v-col
        v-for="product in depositLiked"
        :key="product.id"
        cols="12" sm="6" md="4"
      >
        <router-link :to="`/deposit/${product.id}`" style="text-decoration: none;">
          <v-card class="pa-4 hover elevation-2">
            <v-card-title>{{ product.financialCompany }}</v-card-title>
            <v-card-subtitle>{{ product.productName }}</v-card-subtitle>
            <v-card-text>
              <div>가입 방법: {{ product.joinWay }}</div>
              <div class="text-caption text-grey">비고: {{ product.etcNote }}</div>
            </v-card-text>
          </v-card>
        </router-link>
      </v-col>
    </v-row>

    <h3 class="text-h6 font-weight-bold mt-6 mb-2">💜 내가 찜한 적금 상품</h3>
    <v-row>
      <v-col
        v-for="product in savingLiked"
        :key="product.id"
        cols="12" sm="6" md="4"
      >
        <router-link :to="`/saving/${product.id}`" style="text-decoration: none;">
          <v-card class="pa-4 hover elevation-2">
            <v-card-title>{{ product.financialCompany }}</v-card-title>
            <v-card-subtitle>{{ product.productName }}</v-card-subtitle>
            <v-card-text>
              <div>가입 방법: {{ product.joinWay }}</div>
              <div class="text-caption text-grey">비고: {{ product.etcNote }}</div>
            </v-card-text>
          </v-card>
        </router-link>
      </v-col>
    </v-row>
  </div>
</template>

<script setup>
defineProps({
  depositLiked: Array,
  savingLiked: Array
})
</script>
