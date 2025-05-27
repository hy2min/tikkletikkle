<template>
  <VContainer class="py-10 px-4 bg-background text-primary" style="max-width: 1200px">
    <!-- Hero Section -->
    <VRow justify="center" align="center" class="mb-10 text-center">
      <VCol cols="12">
        <VImg
          :src="isDark ? '/images/hero-dark.svg' : '/images/hero-light.svg'"
          height="180"
          class="wobble-img mx-auto mb-6"
        />
        <h1 class="text-h4 font-weight-bold mb-2 fade-in">💰 티끌티끌에 오신 걸 환영합니다</h1>
        <p class="text-subtitle-1 mb-6 fade-in">
          AI가 추천하고 비교해주는 똑똑한 금융 플랫폼
        </p>
        <VBtn class="floating-btn" color="primary" size="large" @click="$router.push('/recommend')">
          지금 시작하기
        </VBtn>
      </VCol>
    </VRow>

    <!-- 기능 카드 Section -->
    <VRow>
      <VCol
        v-for="card in cards"
        :key="card.title"
        cols="12"
        md="6"
        lg="4"
        v-intersect="(isIntersecting) => (visible[card.title] = isIntersecting)"
      >
        <transition name="fade-slide">
          <VCard
            v-if="visible[card.title]"
            class="transition-card cursor-pointer bg-surface text-primary"
            :elevation="6"
            @click="$router.push(card.path)"
          >
            <VCardItem>
              <template #prepend>
                <VIcon :icon="card.icon" size="36" color="primary" />
              </template>
              <template #title>
                {{ card.title }}
              </template>
              <template #append>
                <VIcon icon="mdi-chevron-right" />
              </template>
            </VCardItem>
            <VCardText>{{ card.description }}</VCardText>
          </VCard>
        </transition>
      </VCol>
    </VRow>

  </VContainer>
    <!-- Floating Chatbot Button -->  
    <ChatBot />
  
</template>

<script setup>
import { useTheme } from 'vuetify'
import { computed, reactive, ref } from 'vue'
import ChatBot from '@/components/ChatBot.vue'

const theme = useTheme()
const isDark = computed(() => theme.global.current.value.dark)

const dialog = ref(false)
const visible = reactive({})

const cards = [
  {
    title: '예금 비교',
    description: '은행별 예금 금리를 비교해보세요.',
    icon: 'mdi-bank',
    path: '/deposit',
  },
  {
    title: '적금 비교',
    description: '최신 적금 금리를 쉽게 확인하세요.',
    icon: 'mdi-bank-transfer',
    path: '/saving',
  },
  {
    title: '상품 추천',
    description: '원하는 조건에 맞는 상품을 추천해드립니다.',
    icon: 'mdi-lightbulb-on-outline',
    path: '/recommend',
  },
  {
    title: '유튜브 정보',
    description: '금융 관련 유튜브 영상을 확인하세요.',
    icon: 'mdi-video',
    path: '/youtube',
  },
  {
    title: '은행 찾기',
    description: '가까운 은행 위치를 확인해보세요.',
    icon: 'mdi-map-marker',
    path: '/map',
  },
  {
    title: '커뮤니티',
    description: '금융 정보를 자유롭게 나누세요.',
    icon: 'mdi-forum',
    path: '/community',
  },
]
</script>

<style scoped>
.transition-card {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.cursor-pointer {
  cursor: pointer;
}

.floating-btn {
  animation: float 2s ease-in-out infinite;
  transition: transform 0.3s;
}
.floating-btn:hover {
  transform: scale(1.08) translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-6px); }
}

.fade-slide-enter-active {
  transition: all 0.6s ease;
}
.fade-slide-enter-from {
  opacity: 0;
  transform: translateY(20px);
}

.fade-in {
  animation: fadeIn 1s ease-in-out;
}
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.wobble-img {
  animation: wobble 3s ease-in-out infinite;
}
@keyframes wobble {
  0%, 100% { transform: rotate(0deg); }
  25% { transform: rotate(3deg); }
  50% { transform: rotate(-3deg); }
  75% { transform: rotate(1deg); }
}

.chat-float-btn {
  position: fixed;
  bottom: 100px; /* 기존보다 위로 올림 */
  right: 30px;
  z-index: 9999;
}

@keyframes pulse {
  0% { box-shadow: 0 0 0 0 rgba(0, 123, 255, 0.7); }
  70% { box-shadow: 0 0 0 10px rgba(0, 123, 255, 0); }
  100% { box-shadow: 0 0 0 0 rgba(0, 123, 255, 0); }
}
</style>