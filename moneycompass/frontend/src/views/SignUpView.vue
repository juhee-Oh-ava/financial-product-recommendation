<template>
  <div class="container mt-5">
    <div class="row justify-content-center">
      <div class="col-md-6 col-lg-4">
        <div class="card shadow-sm border-0">
          <div class="card-header bg-apricot text-center py-4">
            <h4 class="mb-0 fw-bold text-white">회원가입</h4>
          </div>
          <div class="card-body p-4" style="background-color: #FFFDF9;">
            <form @submit.prevent="signUp">
              <div class="mb-3">
                <label for="username" class="form-label text-brown fw-bold">아이디</label>
                <input type="text" class="form-control" id="username" v-model.trim="username">
              </div>
              <div class="mb-3">
                <label for="email" class="form-label text-brown fw-bold">이메일</label>
                <input type="email" class="form-control" id="email" v-model.trim="email">
              </div>
              <div class="mb-3">
                <label for="password" class="form-label text-brown fw-bold">비밀번호</label>
                <input type="password" class="form-control" id="password" v-model.trim="password">
              </div>
              <div class="mb-4">
                <label for="passwordConfirm" class="form-label text-brown fw-bold">비밀번호 확인</label>
                <input type="password" class="form-control" id="passwordConfirm" v-model.trim="passwordConfirm">
              </div>
              <button type="submit" class="btn btn-acorn btn-lg w-100 shadow-sm">머니컴퍼스 시작하기! 🎓</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { updateLoginStatus } from '@/stores/auth'

const username = ref('')
const password = ref('')
const passwordConfirm = ref('')
const email = ref('')
const router = useRouter()

const signUp = function () {
  axios({
    method: 'post',
    // 👇 중요: urls.py 설정에 맞춰 주소 수정됨
    url: 'http://127.0.0.1:8000/accounts/signup/', 
    data: {
      username: username.value,
      email: email.value,
      password: password.value,
      password1: password.value,
      password2: passwordConfirm.value, // dj-rest-auth는 password2라고 보낼 때도 있음
    }
  })
  .then((res) => {
    const token = res.data.key
    localStorage.setItem('token', token)
    updateLoginStatus()
    alert('환영합니다! 회원가입 완료 🌰')
    router.push({ name: 'home' })
  })
  .catch((err) => {
  console.log('가입 실패 상세:', err.response?.data)
  
  const errorData = err.response?.data
  let errorMessage = '회원가입에 실패했습니다.\n'

  if (errorData) {
    // 서버에서 보내준 에러 메시지들을 하나로 합치기
    Object.keys(errorData).forEach(key => {
      errorMessage += `\n[${key}]: ${errorData[key].join(', ')}`
    })
  } else {
    errorMessage += '서버와 통신이 원활하지 않습니다.'
  }

  alert(errorMessage)
})
}
</script>

<style scoped>
.bg-apricot { background-color: #FFB74D; border-radius: 10px 10px 0 0; }
.btn-acorn { background-color: #8D6E63; color: white; border: none; font-weight: bold; }
.btn-acorn:hover { background-color: #6D4C41; }
.text-brown { color: #5D4037; }
.form-control:focus { border-color: #FFB74D; box-shadow: 0 0 0 0.2rem rgba(255, 183, 77, 0.25); }
</style>