<script setup>

import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'  // ✅ auth store import
import AuthProvider from '@/views/pages/authentication/AuthProvider.vue'
import logo from '@/assets/images/logo.png'

const form = ref({
  username: '',
  password: '',
})

const isPasswordVisible = ref(false)
const auth = useAuthStore() 

const onSubmit = async () => {
  try {
    await auth.login(form.value)
    // router.push('/')
  } catch (err) {
    console.error(err)
    alert('회원가입 실패!')
  }
}
</script>

<template>
  <div class="auth-wrapper d-flex align-center justify-center pa-4">
    <VCard
      class="auth-card pa-4 pt-7"
      max-width="448"
    >
      <VCardItem class="justify-center">
        <template #prepend>
          <div class="d-flex">
            <VImg
              class="d-flex text-primary"
              height="60" width="60"
              :src="logo"
            />
          </div>
        </template>

        <VCardTitle class="text-2xl font-weight-bold">
          <span class="text-h6 font-weight-bold" style="color:#696cff" >티끌</span> 
          <span class="text-h6 font-weight-bold" style="color:#3a9aff" >티끌</span> 
        </VCardTitle>
      </VCardItem>

      <VCardText class="pt-2">
<h5 class="text-h6 mb-1">당신의 재테크 파트너, 티끌티끌 🤝</h5>
<p class="mb-0">작은 금융정보도 소중히, 하나하나 쌓아드립니다.</p>
      </VCardText>

      <VCardText>
        <VForm @submit.prevent="onSubmit()">
          <VRow>
            <!-- email -->
            <VCol cols="12">
              <VTextField
                v-model="form.username"
                autofocus
                placeholder="abc123"
                label="아이디"
              />
            </VCol>

            <!-- password -->
            <VCol cols="12">
              <VTextField
                v-model="form.password"
                label="비밀번호"
                placeholder="············"
                :type="isPasswordVisible ? 'text' : 'password'"
                :append-inner-icon="isPasswordVisible ? 'bx-hide' : 'bx-show'"
                @click:append-inner="isPasswordVisible = !isPasswordVisible"
              />

              <!-- login button -->
              <VBtn
                block
                type="submit"
              >
                Login
              </VBtn>
            </VCol>

            <!-- create account -->
            <VCol
              cols="12"
              class="text-center text-base"
            >
              <span>처음 방문하시는분인가요?</span>
              <RouterLink
                class="text-primary ms-2"
                to="/register"
              >
                회원가입 하러가기
              </RouterLink>
            </VCol>

            <VCol
              cols="12"
              class="d-flex align-center"
            >
              <VDivider />
              <span class="mx-4">or</span>
              <VDivider />
            </VCol>

            <!-- auth providers -->
            <VCol
              cols="12"
              class="text-center"
            >
              <AuthProvider />
            </VCol>
          </VRow>
        </VForm>
      </VCardText>
    </VCard>
  </div>
</template>

<style lang="scss" scoped>
@use "@core/scss/template/pages/page-auth.scss";
</style>
