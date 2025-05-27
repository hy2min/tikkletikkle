import { ref } from 'vue';
import { defineStore } from 'pinia';
import { useAuthStore } from './auth';
import axios from 'axios';
import dayjs from 'dayjs';

export const useYoutubeStore = defineStore('youtube', () => {
  const URL = 'https://www.googleapis.com/youtube/v3';
  const API_KEY = import.meta.env.VITE_YOUTUBE_API_KEY;
 const userVideos = ref([])
  const videoList = ref([]);
  const word = ref('');
  const isLoading = ref(false);
  const error = ref(null);
  const BASE_URL = 'http://127.0.0.1:8000'
 const currentPage = ref(1)
  const totalCount = ref(0)
  const itemsPerPage = 10
  const getVideos = async (userInput) => {
    word.value = userInput;
    isLoading.value = true;
    error.value = null;

    try {
      const response = await axios.get(`${URL}/search`, {
        params: {
          key: API_KEY,
          part: 'snippet',
          type: 'video',
          q: word.value,
          maxResults: 30,
        },
      });

      videoList.value = response.data.items.map((item) => ({
        videoId: item.id.videoId,
        title: item.snippet.title,
        description: item.snippet.description,
        publishTime: dayjs(item.snippet.publishTime).format('YYYY-MM-DD'),
        thumbnails: item.snippet.thumbnails.high.url
      }));
      
    } catch (err) {
      error.value = err.response?.data?.error?.message || '데이터를 불러오는 중 오류가 발생했습니다.';
    } finally {
      isLoading.value = false;
    }
  };

  const getUserVideos = async (page) => {
    isLoading.value = true
    error.value = null
    try {
        const res = await axios.get(`${BASE_URL}/api/youtube/?page=${page}`)
        userVideos.value = res.data.results.map((item) => ({
          videoId: item.videoid,
          title: item.title,
          publishTime: item.publishTime,
          thumbnails: item.thumbnails,
        }))
        currentPage.value = page
        totalCount.value = res.data.count
    } catch (err) {
      console.error('유저 영상 목록 불러오기 실패:', err)
      error.value = err.response?.data || '불러오기 오류 발생'
    } finally {
      isLoading.value = false
    }
  }

  return {
  getVideos,
  getUserVideos,
  userVideos,
  videoList,
  isLoading,
  error,
  currentPage,
  totalCount,
  itemsPerPage,
}
},{
  persist: {
    paths: ['videoList'], 
  }
});
