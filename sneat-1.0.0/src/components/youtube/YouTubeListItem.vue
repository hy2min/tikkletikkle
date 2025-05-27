 
<template>
  
      <VCol cols="12" sm="6" md="4" lg="3">
        <VCard
          class="hover:shadow-lg transition-all cursor-pointer"
          @click="goToDetail(props.video.videoId)"
        >
          <VImg
            :src="props.video.thumbnails"
            height="180"
            cover
          />
          <VCardItem>
            <VCardTitle class="text-truncate">
              {{ decodedTitle }}
            </VCardTitle>
            <VCardSubtitle class="text-caption">
              {{ props.video.publishTime }}
            </VCardSubtitle>
          </VCardItem>
        </VCard>
      </VCol>
 
</template>

<script setup>
    import { useRouter } from 'vue-router'
    const router = useRouter()

    const props=defineProps({
        video:Object
    })
    
    const decodedTitle = computed(() => {
      return props.video.title
        .replace(/&quot;/g, '"')   // 큰따옴표
        .replace(/&#39;/g, "'")    // 작은따옴표
    })

    const goToDetail = (videoId) => {
        router.push(`/youtube/${videoId}`)
    }

</script>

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