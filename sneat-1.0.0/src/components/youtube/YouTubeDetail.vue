<script setup>
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useYoutubeDetailStore } from '@/stores/youtubeDetail'
import { storeToRefs } from 'pinia'

const route = useRoute()
const store = useYoutubeDetailStore()
const { video,  isLoading, isLaterVideo } = storeToRefs(store)
const { fetchVideoDetail, registerLaterVideo, unregisterLaterVideo } = store

onMounted(() => {
  const videoId = route.params.videoId
  if (videoId) {
    fetchVideoDetail(videoId)
  }
})

const isExpanded = ref(false)
const toggleDescription = () => {
  isExpanded.value = !isExpanded.value
}

</script>

<template>
  <VContainer>
    <VRow justify="center">
      <VCol cols="12" md="8">
        <VCard v-if="!isLoading">
          <iframe
            :src="video.urls"
            title="YouTube video player"
            frameborder="0"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
            allowfullscreen
            width="100%"
            height="700px"
            style="border-radius: 10px"
          ></iframe>

          <VCardItem py-3>
            <VCardTitle>{{ video.title }}</VCardTitle>
            <VCardSubtitle>업로드 날짜: {{ video.publishedAt }}</VCardSubtitle>
           <VCardText class="text-body-2" :class="{ 'expanded': isExpanded }">
            {{ video.description }}
            </VCardText>
            <div class="text-end">
              <VBtn text color="primary" @click="toggleDescription">
                {{ isExpanded ? '접기' : '더보기' }}
              </VBtn>
            </div>
            <div class="d-flex justify-end mt-4">
              <VBtn
                color="primary"
                v-if="!isLaterVideo"
                @click="registerLaterVideo"
              >
                저장하기
              </VBtn>
              <VBtn
                color="error"
                v-else
                @click="unregisterLaterVideo"
              >
                저장 취소
              </VBtn>
            </div>
          </VCardItem>
        </VCard>
        <VProgressLinear v-else indeterminate color="primary" />
      </VCol>
    </VRow>
  </VContainer>
</template>

<style scoped>
iframe {
  margin-top: 16px;
}
.text-body-2 {
  color: #666;
  white-space: pre-wrap;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  transition: all 0.3s ease;
}
.text-body-2.expanded {
  -webkit-line-clamp: unset;
  display: block;
}
</style>