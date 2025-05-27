<template>
  <VContainer class="py-6" style="max-width: 1200px;">
    
    <!-- 🔘 그래프 토글 버튼 -->
    <VBtnToggle v-model="activeGraph" class="mb-4">
      <VBtn value="stock" color="primary">주식</VBtn>
      <VBtn value="coin" color="primary">코인</VBtn>
    </VBtnToggle>

    <!-- 📈 그래프 표시 -->
    <div v-if="activeGraph === 'stock'">
      <AnalyticsStock />
    </div>
    <div v-else-if="activeGraph === 'coin'">
      <AnalyticsCoin />
    </div>

    <!-- 📚 커뮤니티 섹션 -->
    <VRow class="mb-4 mt-4">
      <VCol cols="6">
        <h2 class="text-h5 font-weight-bold">커뮤니티</h2>
      </VCol>
      <VCol cols="6" class="d-flex justify-end">
        <VBtn color="primary" @click="goCreate">
          <VIcon icon="mdi-pencil" start />
          글 작성
        </VBtn>
      </VCol>
    </VRow>

    <VRow>
      <VCol cols="12" md="6" lg="4" v-for="post in posts" :key="post.id">
        <VCard class="pa-3" hover>
          <VCardTitle class="text-subtitle-1 font-weight-bold">
            {{ post.title }}
          </VCardTitle>
          <VCardSubtitle class="text-body-2 mb-2">
            작성자: {{ post.user || '익명' }}
          </VCardSubtitle>
          <VCardText v-if="post.content" class="text-body-2 text-truncate">
            {{ post.content.slice(0, 80) }}...
          </VCardText>
          <VCardActions class="justify-end">
            <VBtn variant="text" @click="goDetail(post.id)">
              자세히 보기
            </VBtn>
          </VCardActions>
        </VCard>
      </VCol>
    </VRow>

    <div class="text-center mt-6">
      <v-pagination
        v-model="page"
        :length="pageCount"
        @update:modelValue="fetchPage"
        color="primary"
      />
    </div>
  </VContainer>
</template>

<script setup>
import { onMounted, ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useCommunityStore } from '@/stores/community';
import AnalyticsStock from '@/components/graph/AnalyticsStock.vue'
import AnalyticsCoin from '@/components/graph/AnalyticsCoin.vue'
const activeGraph = ref('stock')
const store = useCommunityStore()
const router = useRouter()
const scrollObserver = ref(null)

const posts = computed(() => store.posts)
const goCreate = () => router.push('/community/create')
const goDetail = (id) => router.push(`/community/${id}`)
const page = ref(1)

onMounted(async () => {
  await store.fetchPosts(1)
})

const fetchPage = (p) => {
  store.fetchPosts(p)
}

const pageCount = computed(() =>
  Math.ceil(store.totalCount / store.itemsPerPage)
)

</script>

<style scoped>
.v-progress-circular {
  margin-top: 16px;
}
</style>
