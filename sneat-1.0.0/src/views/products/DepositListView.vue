<template>
  <v-container class="mt-10">
    <v-row align="start" style="column-gap: 24px;">
      <!-- 🔍 좌측 필터 -->
      <v-col cols="12" md="3">
        <v-card class="pa-5" elevation="1">
          <div class="text-h6 font-weight-bold mb-4">🔍 조건 검색</div>

          <v-select
            v-model="filter.bank"
            :items="bankOptions"
            label="🏦 은행명"
            variant="outlined"
            density="compact"
            clearable
            class="mb-4"
          />

          <v-select
            v-model="filter.term"
            :items="termOptions"
            label="⏳ 예치기간 (개월)"
            variant="outlined"
            density="compact"
            clearable
          />

          <v-btn block color="primary" class="mt-4" @click="applyFilter">
            검색
          </v-btn>
        </v-card>
      </v-col>

      <!-- 📋 우측 리스트 -->
      <v-col cols="12" md="8">
        <v-table>
          <thead>
            <tr>
              <th>공시월</th>
              <th>금융회사명</th>
              <th>상품명</th>
              <th>6개월</th>
              <th>12개월</th>
              <th>24개월</th>
              <th>36개월</th>
              <th>찜</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="product in paginatedItems"
              :key="product.fin_prdt_cd"
              @click="goToDetail(product.fin_prdt_cd)"
              style="cursor: pointer;"
            >
              <td>{{ product.month }}</td>
              <td>{{ product.kor_co_nm }}</td>
              <td>{{ product.fin_prdt_nm }}</td>
              <td>{{ product.rates[6] || '-' }}</td>
              <td>{{ product.rates[12] || '-' }}</td>
              <td>{{ product.rates[24] || '-' }}</td>
              <td>{{ product.rates[36] || '-' }}</td>
              <td @click.stop>
                <ProductLikeButton
                  :product-id="product.id"
                  :is-liked="product.is_liked"
                  product-type="deposit"
                  @update-like="val => updateLikeState(product.id, val)"
                />
              </td>
            </tr>
          </tbody>
        </v-table>

        <v-pagination
          v-model="page"
          :length="pageCount"
          class="mt-4"
          color="primary"
        />
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, computed, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useDepositStore } from '@/stores/deposit'
import ProductLikeButton from '@/components/accounts/ProductLikeButton.vue'

const router = useRouter()
const store = useDepositStore()

const page = ref(1)
const itemsPerPage = 18

const filter = reactive({
  bank: null,
  term: null,
})

const resultDeposits = ref([])

const applyFilter = () => {
  resultDeposits.value = store.deposits.filter(p => {
    const matchBank = filter.bank ? p.kor_co_nm === filter.bank : true
    const matchTerm = filter.term
      ? p.options.some(opt => opt.save_trm == filter.term)
      : true
    return matchBank && matchTerm
  })
}

const formattedProducts = computed(() =>
  resultDeposits.value.map(p => {
    const rates = {}
    p.options.forEach(opt => {
      rates[opt.save_trm] = opt.intr_rate2
    })
    return {
      id: p.id,
      is_liked: p.is_liked,
      fin_prdt_cd: p.fin_prdt_cd,
      month: '202504', // 또는 p.dcls_month 등으로 교체 가능
      kor_co_nm: p.kor_co_nm,
      fin_prdt_nm: p.fin_prdt_nm,
      rates
    }
  })
)

const paginatedItems = computed(() => {
  const start = (page.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return formattedProducts.value.slice(start, end)
})

const pageCount = computed(() =>
  Math.ceil(formattedProducts.value.length / itemsPerPage)
)

const bankOptions = computed(() => {
  const all = store.deposits.map(p => p.kor_co_nm)
  return [...new Set(all)].sort()
})

const termOptions = computed(() => {
  const all = store.deposits.flatMap(p => p.options.map(o => o.save_trm))
  return [...new Set(all)].sort((a, b) => a - b)
})

const updateLikeState = (productId, newState) => {
  const target = resultDeposits.value.find(p => p.id === productId)
  if (target) {
    target.is_liked = newState
  }
}


const goToDetail = (id) => {
  router.push(`/deposit/${id}`)
}

onMounted(async () => {
  await store.fetchDeposits()
  resultDeposits.value = store.deposits
})
</script>
