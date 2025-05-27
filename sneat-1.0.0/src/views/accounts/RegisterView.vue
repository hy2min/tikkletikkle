<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'  
import { useRouter } from 'vue-router'
import AuthProvider from '@/views/pages/authentication/AuthProvider.vue'
import logo from '@/assets/images/logo.png'

import axios from 'axios'

const auth = useAuthStore()
const router = useRouter()
const { usernameExists, nicknameExists } = storeToRefs(auth)
usernameExists.value=null
nicknameExists.value=null
const form = ref({
  username: '',
  password1: '',
  password2: '',
  nickname: '',
})

const isPasswordVisible = ref(false)

const checkUsername = () => auth.checkUsername(form.value.username)
const checkNickname = () => auth.checkNickname(form.value.nickname)

const passwordMismatch = computed(() => {
  return form.value.password1 && form.value.password2 && form.value.password1 !== form.value.password2
})

const onSubmit = async () => {
  if (passwordMismatch.value) return alert('비밀번호가 일치하지 않습니다.')
  try {
    await auth.signup(form.value)
  } catch (err) {
    console.error(err)
    alert('회원가입 실패!')
  }
}
</script>

<template>
  <div class="auth-wrapper d-flex align-center justify-center pa-4">
    <VCard class="auth-card pa-4 pt-7" max-width="448">
      <VCardItem class="justify-center">
        <template #prepend>
          <div class="d-flex">
            <VImg class="d-flex text-primary" height="60" width="60" :src="logo" />
          </div>
        </template>
        <VCardTitle class="text-2xl font-weight-bold">
          <span class="text-h6 font-weight-bold" style="color:#696cff">티끌</span> 
          <span class="text-h6 font-weight-bold" style="color:#3a9aff">티끌</span> 
        </VCardTitle>
      </VCardItem>

      <VCardText class="pt-2">
        <h5 class="text-h5 mb-1">티끌 하나, 당신의 시작 🌱</h5>
        <p class="mb-0">작은 습관이 큰 재테크가 됩니다. <strong>지금 함께해요.</strong></p>
      </VCardText>

      <VCardText>
        <VForm @submit.prevent="onSubmit()">
          <VRow>
        <VCol cols="12">
          <VRow>
            <VCol cols="8">
              <VTextField
                v-model="form.username"
                label="아이디"
                placeholder="abc123"
                :error="usernameExists === true"
  
                :error-messages="usernameExists === true ? '이미 사용 중인 아이디입니다.' : ''"
                />
                <span
                  v-if="usernameExists === false"
                  class="text-success text-caption"
                >사용 가능한 아이디입니다.</span>
            </VCol>
            <VCol cols="4">
              <VBtn block color="primary" @click.prevent="checkUsername">중복 확인</VBtn>
            </VCol>
          </VRow>
        </VCol>

        <VCol cols="12">
          <VRow>
            <VCol cols="8">
              <VTextField
                v-model="form.nickname"
                label="닉네임"
                placeholder="열정있는탐구자"
                :error="nicknameExists"
                :error-messages="nicknameExists ? '이미 사용 중인 닉네임입니다.' : ''"
              />
              <span
                v-if="nicknameExists === false"
                class="text-success text-caption"
              >
                사용 가능한 닉네임입니다.
              </span>
            </VCol>
            <VCol cols="4">
              <VBtn block color="primary" @click.prevent="checkNickname">중복 확인</VBtn>
            </VCol>
          </VRow>
        </VCol>


            <VCol cols="12">
              <VTextField
                v-model="form.password1"
                label="비밀번호"
                placeholder="············"
                :type="isPasswordVisible ? 'text' : 'password'"
                :append-inner-icon="isPasswordVisible ? 'bx-hide' : 'bx-show'"
                @click:append-inner="isPasswordVisible = !isPasswordVisible"
              />
            </VCol>

            <VCol cols="12">
              <VTextField
                v-model="form.password2"
                label="비밀번호 확인"
                placeholder="············"
                :type="isPasswordVisible ? 'text' : 'password'"
                :append-inner-icon="isPasswordVisible ? 'bx-hide' : 'bx-show'"
                @click:append-inner="isPasswordVisible = !isPasswordVisible"
                :error="passwordMismatch"
                :error-messages="passwordMismatch ? '비밀번호가 일치하지 않습니다.' : ''"
              />
              <div class="d-flex align-center mt-1 mb-4"></div>
              <VBtn block type="submit"   :disabled="usernameExists || nicknameExists || passwordMismatch">회 원 가 입</VBtn>
            </VCol>

            <VCol cols="12" class="text-center text-base">
              <span>이미 회원이신가요?</span>
              <RouterLink class="text-primary ms-2" to="/login">
                로그인 하러 가기 
              </RouterLink>
            </VCol>

            <VCol cols="12" class="d-flex align-center">
              <VDivider />
              <span class="mx-4">or</span>
              <VDivider />
            </VCol>

            <VCol cols="12" class="text-center">
              <AuthProvider />
            </VCol>
          </VRow>
        </VForm>
      </VCardText>
    </VCard>
  </div>
</template>

<style lang="scss">
@use "@core/scss/template/pages/page-auth.scss";
</style>
