// src/stores/community.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'



export const useCommunityStore = defineStore('community', () => {
  const posts = ref([])
  const post = ref(null)
  const BASE_URL = 'http://127.0.0.1:8000'

  const currentPage = ref(1)
  const totalCount = ref(0)
  const itemsPerPage = 10

  const fetchPosts = async (page) => {
    try {
      const res = await axios.get(`${BASE_URL}/api/communities/?page=${page}`)
      posts.value = res.data.results
      currentPage.value = page
      totalCount.value = res.data.count
    } catch (err) {
      console.error(err)
    }
  }

const fetchPost = (id) => {
  return axios({
    method: 'GET',
    url: `${BASE_URL}/api/communities/${id}/`
  })
  .then(res => {
    post.value = res.data
    })
    .catch(err =>{
      console.log(err.data)
    })
  }
  const createPost = (data) => {
    return axios({
      method: 'POST',
      url: `${BASE_URL}/api/communities/`,
      data: data,
      // headers: {
      //   Authorization: `Token ${token()}`
      // }
    })
    .then(res => {
      console.log(res.data)
    })
    .catch(err =>{
      console.log(err.data)
  })
    
  }

  const updatePost = (id, data) => {
    return axios({
      method: 'PUT',
      url: `${BASE_URL}/api/communities/${id}/`,
      data: data,
      // headers: {
      //   Authorization: `Token ${token()}`
      // }
    })
    .then(res => {
      console.log(res.data)
    })
    .catch(err =>[
      console.log(err.data)
    ])
    
  }

  const deletePost = (id) => {
    axios({
      method: 'DELETE',
      url: `${BASE_URL}/api/communities/${id}/`,
      // headers:{
      //   Authorization: `Token ${token()}`
      // }
    })
    .then(res => console.log('삭제 완료'))
    .catch(err => console.log(err.data))
  }

  const fetchComments = (postId) => {
    return axios({
      method: 'GET',
      url: `${BASE_URL}/api/communities/${postId}/comments/`,
    })
    .then(res => res.data.results)
    .catch(err => console.log(err.data))
  }

  const createComment = (postId, content) => {
    return axios({
      method: 'POST',
      url: `${BASE_URL}/api/communities/${postId}/comments/`,
      data: {content},
      // headers: {
      //   Authorization: `Token ${token()}`
      // }
    })
    .then(res => res.data)
    .catch(err => console.log(err.data))
  }

  const deleteComment = (postId, commentId) => {
    return axios({
      method: 'DELETE',
      url: `${BASE_URL}/api/communities/${postId}/comments/${commentId}/`,
      // headers:{
      //   Authorization: `Token ${token()}`
      // }
    })
    .then(() => console.log('댓글 삭제 완료'))
    .catch(err => console.log(err.data))
  }

  return { 
    posts, post,currentPage, totalCount,itemsPerPage,
    fetchPosts, fetchPost,
    createPost, updatePost, deletePost,
    fetchComments, createComment, deleteComment
  }
})
