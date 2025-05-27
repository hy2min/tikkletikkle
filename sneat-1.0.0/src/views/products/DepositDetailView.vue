<template>
  <v-container v-if="deposit">
    <v-row>
      <v-col cols="12">
        <h1 class="text-h5 font-weight-bold mb-2">{{ deposit.fin_prdt_nm }}</h1>
        <p class="text-subtitle-1">{{ deposit.kor_co_nm }}</p>

        <v-divider class="my-4"></v-divider>

        <p><strong>가입 방법:</strong> {{ deposit.join_way }}</p>
        <p><strong>가입 대상:</strong> {{ deposit.join_member }}</p>
        <p><strong>우대 조건:</strong> {{ deposit.spcl_cnd }}</p>
        <p><strong>기타 안내:</strong> {{ deposit.etc_note }}</p>

        <v-divider class="my-4"></v-divider>

        <h2 class="text-h6 font-weight-medium mb-2">이자율 옵션</h2>
        <v-table density="compact">
          <thead>
            <tr>
              <th>예치기간</th>
              <th>금리유형</th>
              <th>기본금리(%)</th>
              <th>최고우대금리(%)</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="option in deposit.options" :key="option.save_trm">
              <td>{{ option.save_trm }}개월</td>
              <td>{{ option.intr_rate_type_nm }}</td>
              <td>{{ option.intr_rate }}</td>
              <td>{{ option.intr_rate2 }}</td>
            </tr>
          </tbody>
        </v-table>

        <v-btn color="primary" class="mt-4" @click="goBack">목록으로</v-btn>
      </v-col>
    </v-row>
  </v-container>
  <v-container v-else>
    <v-row>
      <v-col cols="12">
        <v-progress-circular indeterminate color="primary"></v-progress-circular>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useDepositStore } from '@/stores/deposit'

const route = useRoute()
const router = useRouter()
const store = useDepositStore()
const { selectedDeposit: deposit } = storeToRefs(store)
const depositId = route.params.id

onMounted(() => {
    console.log('요청중',depositId)
  store.fetchDepositDetail(depositId)
})



const goBack = () => {
  router.push('/deposit')
}
</script>
