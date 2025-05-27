<template>
  <v-icon
    class="heart-icon"
    :class="{ liked: isLiked }"
    @click.stop="handleToggle"
  >
    {{ isLiked ? 'mdi-heart' : 'mdi-heart-outline' }}
  </v-icon>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()

const props = defineProps({
  productId: Number,
  isLiked: Boolean,
  productType: String
})

const emit = defineEmits(['update-like'])

const isLiked = ref(props.isLiked)

watch(() => props.isLiked, val => {
  isLiked.value = val
})

const handleToggle = () => {
  console.log('🧡', props.productType, props.productId)
  axios({
    method: 'post',
    url: `http://127.0.0.1:8000/api/like/${props.productType}/${props.productId}/`
  })
    .then(() => {
      isLiked.value = !isLiked.value
      emit('update-like', isLiked.value)
    })
    .catch(err => {
      if (err.response?.status === 400) {
        alert('프로필을 먼저 작성해주세요.')
        router.push('/profile')
      } else {
        console.error('찜 토글 실패', err)
      }
    })
}
</script>

<style scoped>
.heart-icon {
  font-size: 20px;
  color: #bbb;
  cursor: pointer;
  transition: transform 0.2s ease, color 0.2s ease;
}

.heart-icon.liked {
  color: #ff5b99;
  transform: scale(1.3);
}
</style>
