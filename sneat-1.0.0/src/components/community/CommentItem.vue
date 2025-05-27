// 📁 src/components/community/CommentItem.vue
<template>
  <VListItem class="py-2 px-2">
    <div class="d-flex justify-space-between align-center w-100">
      <div>
        <VListItemTitle class="text-body-2 font-weight-medium">
          {{ comment.user?.nickname || '익명' }}
        </VListItemTitle>
        <VListItemSubtitle class="text-subtitle-1 font-weight-bold mb-4">
          {{ comment.content }}
        </VListItemSubtitle>
      </div>
      <VBtn
        v-if="isOwner"
        icon
        size="x-small"
        variant="text"
        color="error"
        @click="onDelete"
      >
        <VIcon icon="mdi-trash-can-outline" size="20" />
      </VBtn>
    </div>
  </VListItem>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useCommunityStore } from '@/stores/community'
import { computed } from 'vue'

const props = defineProps({
  comment: Object,
})

const emit = defineEmits(['deleted'])
const auth = useAuthStore()
const store = useCommunityStore()

const isOwner = computed(() => auth.user?.id === props.comment.user?.id)

const onDelete = () => {
  if (confirm('댓글을 삭제하시겠습니까?')) {
    store.deleteComment(props.comment.post, props.comment.id)
      .then(() => emit('deleted'))
      .catch(err => console.log(err))
  }
}
</script>

<style scoped>
.v-list-item {
  border-radius: 6px;
  margin-bottom: 6px;
}
</style>
