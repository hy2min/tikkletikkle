<template>
  <v-container v-if="saving">
    <h2 class="text-h5 font-weight-bold mb-2">{{ saving.fin_prdt_nm }}</h2>
    <p>{{ saving.kor_co_nm }}</p>
    <v-divider class="my-3" />

    <p><strong>가입 방법:</strong> {{ saving.join_way }}</p>
    <p><strong>가입 대상:</strong> {{ saving.join_member }}</p>
    <p><strong>우대 조건:</strong> {{ saving.spcl_cnd }}</p>
    <p><strong>기타 안내:</strong> {{ saving.etc_note }}</p>

    <v-divider class="my-3" />

    <h3 class="text-h6">이자율 옵션</h3>
    <v-table>
      <thead>
        <tr>
          <th>예치기간</th>
          <th>금리유형</th>
          <th>기본금리</th>
          <th>우대금리</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="opt in saving.options" :key="opt.save_trm">
          <td>{{ opt.save_trm }}개월</td>
          <td>{{ opt.intr_rate_type_nm }}</td>
          <td>{{ opt.intr_rate }}</td>
          <td>{{ opt.intr_rate2 }}</td>
        </tr>
      </tbody>
    </v-table>

    <v-btn class="mt-4" color="primary" @click="goBack">목록으로</v-btn>
  </v-container>

  <v-container v-else>
    <v-progress-circular indeterminate color="primary" />
  </v-container>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { onMounted } from 'vue'
import { useSavingStore } from '@/stores/saving'

const route = useRoute()
const router = useRouter()
const store = useSavingStore()
const { selectedSaving:saving } = storeToRefs(store)
const savingCode = route.params.id

onMounted(() => {
  store.fetchSavingDetail(savingCode)
})

const goBack = () => {
  router.push('/saving')
}
</script>
