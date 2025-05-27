// 📁 src/pages/community/Form.vue
<template>
  <VContainer class="py-10" >
    <VCard class="mx-auto px-8 py-6 rounded-xl elevation-3" max-width="700">
      <VCardTitle class="text-h5 font-weight-bold mb-6 text-primary">
        ✍️ 게시글 {{ isEdit ? '수정하기' : '작성하기' }}
      </VCardTitle>

      <VForm @submit.prevent="onSubmit" class="d-flex flex-column gap-6">
        <VTextField
          v-model="title"
          label="제목을 입력하세요"
          variant="solo-filled"
          density="comfortable"
          placeholder="예: 오늘의 금융 이슈 정리"
          hide-details
          color="primary"
        />

        <VTextarea
          v-model="content"
          label="내용을 입력하세요"
          rows="10"
          auto-grow
          variant="solo-filled"
          density="comfortable"
          placeholder="내용을 자유롭게 작성해주세요."
          hide-details
          color="primary"
        />

        <div class="d-flex justify-end mt-2">
          <VBtn type="submit" color="primary" size="large" class="px-6">
            <VIcon icon="mdi-check-circle-outline" start />
            {{ isEdit ? '수정 완료' : '작성 완료' }}
          </VBtn>
        </div>
      </VForm>
    </VCard>
  </VContainer>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'

const route = useRoute()
const router = useRouter()
const store = useCommunityStore()
const isEdit = route.path.includes('edit')

const title = ref('')
const content = ref('')

onMounted(() => {
  if (isEdit) {
    store.fetchPost(route.params.id).then(() => {
      title.value = store.post.title || ''
      content.value = store.post.content || ''
    })
  }
})

const onSubmit = async () => {
  const payload = {
    title: title.value,
    content: content.value,
  }
  if (isEdit) {
    await store.updatePost(route.params.id, payload)
  } else {
    await store.createPost(payload)
  }
  router.push('/community')
}
</script>
