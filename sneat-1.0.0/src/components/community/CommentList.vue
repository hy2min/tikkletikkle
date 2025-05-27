// 📁 src/components/community/CommentList.vue
<template>
  <div class="mt-10 px-0">
    <h3 class="text-subtitle-1 font-weight-bold mb-4">
      <VIcon icon="mdi-comment-text-multiple-outline" class="mr-1" /> 댓글
    </h3>

    <VList class="rounded-lg border py-2 px-3" density="comfortable">
      <CommentItem
        v-for="comment in comments"
        :key="comment.id"
        :comment="comment"
        @deleted="fetchComments"
      />
    </VList>

    <div class="d-flex align-center mt-4">
      <VTextarea
        v-model="content"
        label="댓글 입력"
        auto-grow
        hide-details
        rows="2"
        class="flex-grow-1 me-2"
        density="compact"
        variant="outlined"
      />
      <VBtn icon color="primary" size="large" class="rounded-circle" @click="createComment">
        <VIcon icon="mdi-send" />
      </VBtn>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
import CommentItem from './CommentItem.vue'
import { useAuthStore } from '@/stores/auth'

const store = useCommunityStore()
const route = useRoute()
const auth = useAuthStore()
const content = ref('')
const comments = ref([])

const fetchComments = () => {
  store.fetchComments(route.params.id)
    .then(res => {
      comments.value = res
    })
    .catch(err => {
      console.log(err)
    })
}

const createComment = () => {
  if (!auth.isAuthenticated) {
    alert('로그인이 필요합니다.')
    return
  }
  if (!content.value.trim()) return
  store.createComment(route.params.id, content.value)
    .then(() => {
      content.value = ''
      fetchComments()
    })
    .catch(err => {
      console.log(err)
    })
}

onMounted(() => {
  fetchComments()
})
</script>

<style scoped>
.v-list {
  border: 1px solid #ddd;
  border-radius: 12px;
  padding: 8px 12px;
  margin-left: -12px;
  margin-right: -12px;
}
</style>
