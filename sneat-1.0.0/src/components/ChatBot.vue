<template>
  <div>
    <v-btn
      icon
      color="primary"
      class="chatbot-fab"
      @click="toggleChat"
    >
      <v-icon size="28" color="white">mdi-robot</v-icon>
    </v-btn>

    <v-dialog v-model="showChat" width="420" persistent>
      <v-card class="chatbot-dialog">
        <v-toolbar color="primary" dark flat class="toolbar">
          <div class="toolbar-header">
            <v-icon class="mr-2" color="white">mdi-robot</v-icon>
            <v-toolbar-title class="font-weight-bold text-white">금융 AI 도우미</v-toolbar-title>
          </div>
          <v-spacer />
          <v-btn icon class="close-btn" @click="showChat = false">
            <v-icon color="white">mdi-close</v-icon>
          </v-btn>
        </v-toolbar>

        <v-card-text class="chatbox">
          <div v-for="(msg, i) in store.messages" :key="i" :class="['message', msg.from]">
            <div class="bubble">{{ msg.content }}</div>
          </div>

          <div v-if="store.loading" class="loading">
            <span class="dot-flashing"></span>
            <span class="loading-text">답변 생성 중...</span>
          </div>
        </v-card-text>

        <v-card-actions class="chatbox-actions">
          <div class="input-wrapper">
            <v-text-field
              v-model="userInput"
              placeholder="질문을 입력하세요"
              variant="outlined"
              density="comfortable"
              hide-details
              class="chat-input"
              @keyup.enter="onSend"
            />
            <v-btn icon @click="onSend" class="send-btn">
              <v-icon color="primary">mdi-send</v-icon>
            </v-btn>
          </div>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useChatbotStore } from '@/stores/chatbot.js'
import { useRouter } from 'vue-router'

const router = useRouter()
const store = useChatbotStore()
const userInput = ref('')
const showChat = ref(false)

const toggleChat = () => {
  showChat.value = !showChat.value
  if (showChat.value && store.messages.length === 0) {
    store.messages.push({ from: 'bot', content: '안녕하세요! 무엇을 도와드릴까요?' })
  }
}

const onSend = () => {
  if (!userInput.value.trim()) return
  store.sendMessage(userInput.value)
  userInput.value = ''
}

watch(
  () => store.messages[store.messages.length - 1],
  (latest) => {
    if (latest?.redirect) {
       setTimeout(() => {
        router.push('/profile')
      }, 2000)
    }
  }
)

</script>

<style scoped>
.chatbot-fab {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 1000;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  background-color: #1976d2;
  border-radius: 50%;
}

.chatbot-dialog {
  height: 600px;
  max-height: 600px;
  display: flex;
  flex-direction: column;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-left: 16px;
  padding-right: 8px;
}

.toolbar-header {
  display: flex;
  align-items: center;
}

.close-btn:hover {
  opacity: 1;
}

.chatbox {
  flex: 1;
  overflow-y: auto;
  background-color: #f4f7fa;
  padding: 16px;
  display: flex;
  flex-direction: column;
}

.message {
  margin-bottom: 8px;
  display: flex;
}

.user {
  justify-content: flex-end;
}

.bot {
  justify-content: flex-start;
}

.bubble {
  max-width: 75%;
  padding: 10px 14px;
  border-radius: 16px;
  word-break: break-word;
  white-space: pre-wrap;
}

.user .bubble {
  background: #1976d2;
  color: white;
  border-radius: 16px 16px 0 16px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.bot .bubble {
  background: #eeeeee;
  color: #333;
  border-radius: 16px 16px 16px 0;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.chatbox-actions {
  padding: 12px;
  border-top: 1px solid #ddd;
  background-color: #fff;
}

.input-wrapper {
  display: flex;
  align-items: center;
  gap: 8px;
  width: 100%;
}

.chat-input {
  flex: 1;
  font-size: 14px;
}

.send-btn {
  color: #1976d2;
}

.loading {
  display: flex;
  align-items: center;
  gap: 8px;
  justify-content: center;
  margin: 10px 0;
  font-size: 14px;
  color: #888;
}

.dot-flashing {
  width: 10px;
  height: 10px;
  border-radius: 5px;
  background-color: #888;
  animation: dot-flash 1s infinite alternate;
}

@keyframes dot-flash {
  0% { opacity: 0.3; }
  100% { opacity: 1; }
}
</style>
