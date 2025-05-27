<template>
  <VContainer class="py-12">
    <VCard class="mx-auto px-10 py-10 elevation-6 rounded-xl" max-width="860">
      <VCardTitle class="text-h4 font-weight-bold text-primary mb-4">
        {{ post?.title || '제목 없음' }}
      </VCardTitle>

      <VCardSubtitle class="mb-6 d-flex align-center text-grey-darken-1">
        <VIcon icon="mdi-account" size="18" class="mr-1" />
        {{ post?.user?.nickname || '익명' }}
        <VIcon icon="mdi-clock-outline" size="18" class="ml-4 mr-1" />
        {{ formatDate(post?.created_at) }}
      </VCardSubtitle>

      <VDivider class="mb-6" />

      <VCardText class="text-body-1" style="white-space: pre-wrap; font-size: 1.1rem; line-height: 1.8;">
        {{ post?.content || '내용이 없습니다.' }}
      </VCardText>

      <VDivider class="mt-8 mb-4" />

      <VCardActions v-if="isOwner" class="justify-end">
        <VBtn color="primary" variant="elevated" @click="goEdit">
          <VIcon icon="mdi-pencil" start /> 수정
        </VBtn>
        <VBtn color="error" variant="elevated" @click="onDelete">
          <VIcon icon="mdi-delete" start /> 삭제
        </VBtn>
      </VCardActions>
      <CommentList class="mt-10" />

    </VCard>
  </VContainer>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
import { useAuthStore } from '@/stores/auth'
import CommentList from '@/components/community/CommentList.vue'

const route = useRoute()
const router = useRouter()
const store = useCommunityStore()
const authStore = useAuthStore()

const post = computed(() => store.post)
// const isOwner = computed(() => post.value?.user?.id === authStore.user?.id)
const isOwner = computed(() =>
  post.value?.user?.id && authStore.user?.id && post.value.user.id === authStore.user.id
)

const goEdit = () => {
  router.push(`/community/${route.params.id}/edit`)
}

const onDelete = async () => {
  await store.deletePost(route.params.id)
  router.push('/community')
}

const formatDate = function (dateStr) {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  return d.toLocaleString('ko-KR', {
    year: 'numeric', month: 'short', day: 'numeric',
    hour: '2-digit', minute: '2-digit'
  })
}

onMounted(() => {
  store.fetchPost(route.params.id)
 console.log('[post raw]', store.post)
  console.log('[post.value]', post.value)
  console.log('[post.value.user]', post.value?.user)
})
</script>

<style scoped>
.text-medium-emphasis {
  color: rgba(0, 0, 0, 0.6);
  font-size: 0.9rem;
}
</style>