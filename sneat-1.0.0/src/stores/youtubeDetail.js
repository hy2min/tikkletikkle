import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'
import dayjs from 'dayjs'
import { useAuthStore } from '@/stores/auth'

export const useYoutubeDetailStore = defineStore('youtubeDetail', () => {
  const video = ref({})
  const isLoading = ref(true)
  const isLaterVideo = ref(false)
  const videoList = ref([])

  const auth = useAuthStore()
  const authHeader = () => ({ headers: { Authorization: `Token ${auth.token}` } })

  const fetchVideoDetail = async (videoId) => {
    isLoading.value = true
    try {
      const response = await axios.get(`https://www.googleapis.com/youtube/v3/videos`, {
        params: {
          key: import.meta.env.VITE_YOUTUBE_API_KEY,
          part: 'snippet',
          id: videoId,
        },
      })

      const item = response.data.items[0]
      video.value = {
        videoId: item.id,
        title: item.snippet.title,
        description: item.snippet.description,
        publishedAt: dayjs(item.snippet.publishedAt).format('YYYY-MM-DD'),
        thumbnails: item.snippet.thumbnails.high.url,
        urls: `https://www.youtube.com/embed/${item.id}?autoplay=1`
      }

      await updateIsLaterVideo()
    } catch (error) {
      console.error('비디오 정보 불러오기 실패:', error)
    } finally {
      isLoading.value = false
    }
  }

  const updateIsLaterVideo = async () => {
    try {
      const response = await axios.get('http://127.0.0.1:8000/api/youtube/')
      const savedIds = response.data.results.map(v => v.videoid)
      isLaterVideo.value = savedIds.includes(video.value.videoId)
    } catch (error) {
      console.error('isLaterVideo 체크 실패:', error)
    }
  }

  const registerLaterVideo = async () => {
    try {
      await axios.post('http://127.0.0.1:8000/api/youtube/save/', {
        videoid: video.value.videoId,
        title: video.value.title,
        thumbnails: video.value.thumbnails,
        urls: video.value.urls,
      }, authHeader())
      isLaterVideo.value = true
    } catch (error) {
      console.error('동영상 저장 실패:', error)
    }
  }

  const unregisterLaterVideo = async () => {
    try {
      await axios.delete(`http://127.0.0.1:8000/api/youtube/${video.value.videoId}/`)
      isLaterVideo.value = false
    } catch (error) {
      console.error('동영상 삭제 실패:', error)
    }
  }

  const fetchSavedVideoDetails = async () => {
    isLoading.value = true
    try {
      const response = await axios.get('http://127.0.0.1:8000/api/youtube/')
      videoList.value = response.data.map(item => ({
        videoId: item.videoid,
        title: item.title,
        thumbnails: item.thumbnails,
        publishTime: '',
        urls: item.urls,
      }))
    } catch (error) {
      console.error('저장된 동영상 목록 가져오기 실패:', error)
    } finally {
      isLoading.value = false
    }
  }

  return {
    video,
    isLoading,
    isLaterVideo,
    videoList,
    fetchVideoDetail,
    registerLaterVideo,
    unregisterLaterVideo,
    updateIsLaterVideo,
    fetchSavedVideoDetails,
  }
})
