<template>

  <VContainer style="max-width: 1200px;">
  <Profile/>

  <VCardTitle class="text-h6 font-weight-bold mt-6 mb-2">
    내가 저장한 영상
  </VCardTitle>

  <VRow>
     <YouTubeListItem
        v-for="video in youtube.userVideos"
        :key="video.videoid"
        :video="video"
      />
  </VRow>
    <div class="text-center mt-6">
      <v-pagination
        v-model="page"
        :length="pageCount"
        @update:modelValue="fetchPage"
        color="primary"
      />
    </div>

   <VDivider class="my-6" />

    <VCardTitle class="text-h6 font-weight-bold mb-3">
         내가 찜한 예금 상품
      </VCardTitle>
      <DepositLikeList :items="depositLikes" />
  
    <VCardTitle class="text-h6 font-weight-bold mb-3">
         내가 찜한 적금 상품
      </VCardTitle>
      <SavingLikeList :items="savingLikes" />


  </VContainer>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios';
import { useYoutubeStore } from '@/stores/youtube'
import YouTubeListItem from '@/components/youtube/YouTubeListItem.vue'
import Profile from '@/components/profile/Profile.vue'
import DepositLikeList from '@/components/profile/DepositLikeList.vue';
import SavingLikeList from '@/components/profile/SavingLikeList.vue';


const youtube = useYoutubeStore()
const page = ref(1)
const depositLikes = ref([])
const savingLikes = ref([])


onMounted(() => {
  youtube.getUserVideos(1) 
})

axios({
  method:'GET',
  url: 'http://localhost:8000/api/accounts/profile/like/'
})
.then(res => {
  depositLikes.value = res.data.deposit_likes
  savingLikes.value = res.data.saving_likes
})
.catch(err => console.log(err.data))



const fetchPage = (p) => {
  youtube.getUserVideos(p)
}


const pageCount = computed(() =>
  Math.ceil(youtube.totalCount / youtube.itemsPerPage)
)
</script>
