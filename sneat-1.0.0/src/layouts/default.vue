<script setup>
import { ref } from 'vue'
import { useTheme } from 'vuetify'
import Footer from '@/layouts/components/Footer.vue'
import logo from '@/assets/images/logo.png'
import { useAuthStore } from '@/stores/auth'

const drawer = ref(false)
const theme = useTheme()
const auth = useAuthStore()

const toggleDarkMode = () => {
  theme.global.name.value = theme.global.current.value.dark ? 'light' : 'dark'
}
</script>

<template>
  <VApp>
    <!-- 상단 네비게이션 바 -->
    <VAppBar app flat color="white" elevation="1" height="56">
      <VContainer class="navbar-container d-flex justify-space-between align-center">
        <div class="d-flex align-center" @click="$router.push('/')" style="cursor: pointer;">
          <VImg :src="logo" height="60" width="60" class="me-2" />
          <span class="text-h6 font-weight-bold" style="color:#696cff">티끌 </span>
          <span class="text-h6 font-weight-bold" style="color:#3a9aff">티끌 </span>
        </div>

        <div class="d-flex align-center gap-2">
          <VBtn icon @click="toggleDarkMode" :title="'다크모드 토글'">
            <VIcon :icon="theme.global.current.value.dark ? 'mdi-weather-sunny' : 'mdi-weather-night'" />
          </VBtn>
          <template v-if="$vuetify.display.width >= 700">
          <template v-if="auth.isAuthenticated">
            <VBtn class="font-weight-medium" v-on:click="$router.push('/profile')">안녕하세요, {{ auth.user?.nickname }}님</VBtn>
            <VBtn text color="on-surface" @click="auth.logout">로그아웃</VBtn>
          </template>

          <template v-else>
            <VBtn text color="on-surface" @click="$router.push('/login')">로그인</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/register')">회원가입</VBtn>
          </template>
          </template>
        </div>
      </VContainer>
    </VAppBar>

    <!-- 메뉴 바 -->
    <VAppBar app flat color="grey-lighten-4" height="48">
      <template v-if="$vuetify.display.width >= 700">
        <VContainer class="d-flex align-center justify-center ga-4">
           <VBtn text color="on-surface" @click="$router.push('/deposit')">예금 비교</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/saving')">적금 비교</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/youtube')">정보 찾기</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/map')">은행 찾기</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/recommend')">상품 추천</VBtn>
            <VBtn text color="on-surface" @click="$router.push('/community')">커뮤니티</VBtn>
        </VContainer>
      </template>
      <template v-else>
        <VContainer class="d-flex align-center justify-end">
          <VBtn icon @click="drawer = !drawer">
            <VIcon icon="mdi-menu" />
          </VBtn>
        </VContainer>
      </template>
    </VAppBar>

    <!-- 모바일 드롭다운 메뉴 -->
    <VNavigationDrawer v-model="drawer" location="right" temporary>
        <VCard class="mt-4">
          <VRow class="text-center">
            <VCol cols="6" v-if="!auth.isAuthenticated">
              <VBtn icon @click="$router.push('/login')">
                <VIcon icon="mdi-login" size="20" />
              </VBtn>
              <div class="py-2" style="font-size: 12px">로그인</div>
            </VCol>
            <VCol cols="6" v-if="!auth.isAuthenticated">
              <VBtn icon @click="$router.push('/register')">
                <VIcon icon="mdi-account-plus" size="20" />
              </VBtn>
              <div class="py-2" style="font-size: 12px">회원가입</div>
            </VCol>
            <VCol cols="6" v-if="auth.isAuthenticated">
              <VBtn icon @click="$router.push('/profile')">
                <VIcon icon="mdi-account" size="20" />
              </VBtn>
              <div class="py-2" style="font-size: 11px;">{{ auth.user?.nickname }}</div>
            </VCol>
            <VCol cols="6" v-if="auth.isAuthenticated">
              <VBtn icon @click="auth.logout">
                <VIcon icon="mdi-logout" size="20"  />
              </VBtn>
              <div style="font-size: 11px;">로그아웃</div>
            </VCol>
          </VRow>
        </VCard>
      <VList nav>
      <VListItem prepend-icon="mdi-bank" title="예금 비교" @click="$router.push('/deposit')" />
      <VListItem prepend-icon="mdi-bank-transfer" title="적금 비교" @click="$router.push('/saving')" />
      <VListItem prepend-icon="mdi-video" title="정보 찾기" @click="$router.push('/youtube')" />
      <VListItem prepend-icon="mdi-map-marker" title="은행 찾기" @click="$router.push('/map')" />
      <VListItem prepend-icon="mdi-lightbulb-on-outline" title="상품 추천" @click="$router.push('/recommend')" />
      <VListItem prepend-icon="mdi-forum" title="커뮤니티" @click="$router.push('/community')" />
      </VList>
    </VNavigationDrawer>

    <!-- 본문 -->
    <VMain class="main-content">
        <VContainer fluid>
              <RouterView />
        </VContainer>
    </VMain>

    <Footer />
  </VApp>
</template>

<style scoped>
.v-toolbar-title {
  font-weight: bold;
  font-size: 1.25rem;
}

.main-content {
  padding-top: 100px;
  padding-left: 24px;
  padding-right: 24px;
}

.navbar-container {
  max-width: 1200px;
}
</style>
