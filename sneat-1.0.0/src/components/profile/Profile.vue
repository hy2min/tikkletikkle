<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useProfileStore } from '@/stores/profile'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const store = useProfileStore()
const auth = useAuthStore()
const router = useRouter()

const nickname = ref('')
const originalNickname = ref('')
const nicknameChecked = ref(false)
const age = ref('')
const salary = ref('')
const asset = ref('')
const risk_type = ref('Medium')
const preferred_bank = ref('국민은행')
const profileExists = ref(false)

const nicknameExists = computed(() => auth.nicknameExists)

const checkNickname = async () => {
  if (!nickname.value || nickname.value === originalNickname.value) {
    auth.nicknameExists = false
    nicknameChecked.value = true
    return
  }
  await auth.checkNickname(nickname.value)
  nicknameChecked.value = true
}

watch(nickname, (newVal) => {
  if (newVal !== originalNickname.value) {
    nicknameChecked.value = false
  }
})

onMounted(() => {
  store.fetchProfile().then(() => {
    if (store.profile && store.profile.user) {
      profileExists.value = true
      nickname.value = store.profile.user.nickname || ''
      originalNickname.value = nickname.value
      age.value = store.profile?.age || ''
      salary.value = store.profile?.salary || ''
      asset.value = store.profile?.asset || ''
      risk_type.value = store.profile?.risk_type || ''
      preferred_bank.value = store.profile?.preferred_bank || ''
    } else {
      nickname.value = store.profile.nickname
      originalNickname.value = nickname.value
      profileExists.value = false
    }
  })
})

const editProfile = async () => {
  if (nickname.value !== originalNickname.value && !nicknameExists.value) {
    await auth.updateNickname(nickname.value)
    originalNickname.value = nickname.value
  }

  const payload = {
    age: age.value,
    salary: salary.value,
    asset: asset.value,
    risk_type: risk_type.value,
    preferred_bank: preferred_bank.value,
  }

  if (profileExists.value) {
    await store.updateProfile(payload)
  } else {
    await store.createProfile(payload)
    profileExists.value = true
  }
  router.push('/')
}

const isFormValid = computed(() => {
  const nicknameIsValid =
    nickname.value &&
    (nickname.value === originalNickname.value || (nicknameChecked.value && !nicknameExists.value))

  return (
    nicknameIsValid &&
    age.value &&
    salary.value &&
    asset.value &&
    risk_type.value &&
    preferred_bank.value
  )
})
</script>


<template>

    <VCard title="프로필 정보">
        <VCardText>
  
  <VForm @submit.prevent="editProfile">
    <VRow>
      <VCol cols="12">
        <VRow>
        <VCol cols="12" md="3">
            <label for="nickname">닉네임</label>
        </VCol>
        <VCol cols="8" md="6">
            <VTextField
            id="nickname"
            v-model="nickname"
            placeholder="열정있는탐구자"
            :error="nicknameExists && nickname !== originalNickname"
            :error-messages="nicknameExists && nickname !== originalNickname ? '이미 사용 중인 닉네임입니다.' : ''"
            />
        </VCol>
        <VCol cols="4" md="3" >
            <VBtn block color="primary" @click.prevent="checkNickname">중복 확인</VBtn>
        </VCol>
        </VRow>
      </VCol>

      <VCol cols="12">
        <VRow no-gutters>
          <VCol cols="12" md="3">
            <label for="age">나이</label>
          </VCol>
          <VCol cols="12" md="9">
            <VTextField 
            id="age" 
            v-model="age" 
            placeholder="30" 
            type="number" 
            hide-spin-buttons="false"
            />
          </VCol>
        </VRow>
      </VCol>

      <VCol cols="12">
        <VRow no-gutters>
          <VCol cols="12" md="3">
            <label for="salary">연봉</label>
          </VCol>
          <VCol cols="12" md="9">
            <VSlider
                v-model="salary"
                :min="0"
                :max="100000000"
                :step="1000000"
                thumb-label="always"
                show-ticks="always"
              />
              <div class="text-caption mt-1">{{ Number(asset).toLocaleString() }} 원</div>
            <!-- <VTextField id="salary" v-model="salary" placeholder="50000000" type="number" /> -->
          </VCol>
        </VRow>
      </VCol>

      <VCol cols="12">
        <VRow no-gutters>
          <VCol cols="12" md="3">
            <label for="asset">자산</label>
          </VCol>
          <VCol cols="12" md="9">
            <!-- <VTextField id="asset" v-model="asset" placeholder="100000000" type="number" /> -->
              <VSlider
                v-model="asset"
                :min="0"
                :max="100000000"
                :step="1000000"
                thumb-label="always"
                show-ticks="always"
              />
              <div class="text-caption mt-1">{{ Number(asset).toLocaleString() }} 원</div>
          </VCol>
        </VRow>
      </VCol>

      <VCol cols="12">
        <VRow no-gutters>
          <VCol cols="12" md="3">
            <label for="risk_type">위험 선호도</label>
          </VCol>
          <VCol cols="12" md="9">
            <VSelect
              id="risk_type"
              v-model="risk_type"
              :items="['Low', 'Medium', 'High']"
              placeholder="선택"
            />
          </VCol>
        </VRow>
      </VCol>

      <VCol cols="12">
        <VRow no-gutters>
          <VCol cols="12" md="3">
            <label for="preferred_bank">선호 은행</label>
          </VCol>
          <VCol cols="12" md="9">
            <VSelect
              id="preferred_bank"
              v-model="preferred_bank"
              :items="[
                '국민은행',
                '신한은행',
                '우리은행',
                '하나은행',
                '산업은행',
                '농협',
                '새마을금고',
                '신협',
                '우체국',
                '기업은행',
                '부산은행',
                '대구은행',
                '광주은행',
                '경남은행',
                '전북은행',
                '제주은행',
                '수협'
                ] "
              placeholder="선택"
            />
          </VCol>
        </VRow>
      </VCol>

      <VCol offset-md="3" cols="12" md="9" class="d-flex gap-4">
        <VBtn type="submit" :disabled="!isFormValid">
            프로필 작성
        </VBtn>
      </VCol>
    </VRow>
  </VForm>
            
    </VCardText>
</VCard>

</template>

<style scoped>
</style>
