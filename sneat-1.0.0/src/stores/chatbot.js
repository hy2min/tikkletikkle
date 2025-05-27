import { defineStore } from "pinia";
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";

export const useChatbotStore = defineStore('chatbot', () => {
    const BASE_URL = 'http://127.0.0.1:8000/api/chatbot/'
    const messages = ref([])
    const loading = ref(false)
    const router = useRouter()

    const sendMessage = function (content) {
        messages.value.push({from:'user', content})
        loading.value = true

        return axios({
            method: 'POST',
            url: `${BASE_URL}`,
            data:{message:content}
            })
            .then(res => {
                if (res.data.redirect) {
                    messages.value.push({from:'bot', content: '프로필이 없습니다. 프로필 페이지로 이동할게요.', redirect: true})
                } else if (res.data.reply) {
                    messages.value.push({from: 'bot', content: res.data.reply})
                } else if (res.data.explanation) {
                    messages.value.push({from: 'bot', content: `🔍 감정 분석 결과: ${res.data.sentiment}\n\n📘 한국어 설명:\n${res.data.explanation}`})
                } else {
                    messages.value.push({from: 'bot', content: '알 수 없는 응답입니다.'})
                }
            })
            .catch(err =>{
                messages.value.push({from: 'bot', content: '에러가 발생했습니다.'})
                console.log(err.data)
            })
            .finally(() =>{
                loading.value = false
            })
        }
        
        const clearMessages = function () {
            messages.value = []
        }

        return {
            messages,
            loading,
            sendMessage,
            clearMessages
        }
        })
    