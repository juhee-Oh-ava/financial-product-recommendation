<template>
  <div class="container mt-5">
    <div class="row justify-content-center">
      <div class="col-md-6 col-lg-4">
        <div class="card shadow-sm border-0">
          <div class="card-header bg-apricot text-center py-4">
            <h4 class="mb-0 fw-bold text-white">로그인</h4>
          </div>
          <div class="card-body p-4" style="background-color: #FFFDF9;">
            <form @submit.prevent="logIn">
              <div class="mb-3">
                <label for="username" class="form-label text-brown fw-bold">아이디</label>
                <input type="text" class="form-control" id="username" v-model.trim="username">
              </div>
              <div class="mb-4">
                <label for="password" class="form-label text-brown fw-bold">비밀번호</label>
                <input type="password" class="form-control" id="password" v-model.trim="password">
              </div>
              <button type="submit" class="btn btn-acorn btn-lg w-100 shadow-sm">입장! 🌰</button>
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
import { updateLoginStatus } from '@/stores/auth' // 상태 업데이트 함수 가져오기

const username = ref('')
const password = ref('')
const router = useRouter()

const logIn = function () {
  axios({
    method: 'post',
    url: 'http://127.0.0.1:8000/accounts/login/',
    data: {
      username: username.value,
      password: password.value
    }
  })
  .then((res) => {
    localStorage.setItem('token', res.data.key)
    updateLoginStatus()
    router.push({ name: 'home' }) 
  })
  .catch((err) => {
    console.log('로그인 실패', err)
    alert('아이디 또는 비밀번호를 확인해주세요 🐿️')
  })
}
</script>

<style scoped>
/* 동일한 스타일 적용 */
.bg-apricot { background-color: #FFB74D; border-radius: 10px 10px 0 0; }
.btn-acorn { background-color: #8D6E63; color: white; border: none; font-weight: bold; }
.btn-acorn:hover { background-color: #6D4C41; }
.text-brown { color: #5D4037; }
.form-control:focus { border-color: #FFB74D; box-shadow: 0 0 0 0.2rem rgba(255, 183, 77, 0.25); }
</style>