<script setup>
import { useYoutubeStore } from '@/stores/youtube'
import YouTubeListItem from '@/components/youtube/YouTubeListItem.vue'
import { ref, onMounted } from 'vue'

const youtube = useYoutubeStore()
const searchWord = ref('')

const searchVideos = () => {
  if (searchWord.value.trim()) {
    youtube.getVideos(searchWord.value+' 주식')
  }
}
</script>

<template>
  <VContainer style="max-width: 1200px;">
    <VRow class="mb-4">
      <VCol cols="12" sm="10">
        <VTextField
          v-model="searchWord"
          label="검색어를 입력하세요"
          dense
          outlined
          @keydown.enter="searchVideos"
        />
      </VCol>
      <VCol cols="12" sm="2">
        <VBtn block color="primary" @click="searchVideos">검색</VBtn>
      </VCol>
    </VRow>
     <VRow>
    <YouTubeListItem  v-for="video in youtube.videoList" :key="video.videoId" :video="video"/>
    </VRow>
  </VContainer>
</template>

<style scoped>
.cursor-pointer {
  cursor: pointer;
}
.text-truncate {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
