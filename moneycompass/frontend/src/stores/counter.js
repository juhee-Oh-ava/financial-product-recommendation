import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { updateLoginStatus } from './auth' // 👈 방금 수정한 파일 import

export const useCounterStore = defineStore('counter', () => {
  const router = useRouter()
  const token = ref(localStorage.getItem('token')) // 초기값은 로컬스토리지에서

  // ... (count, increment 등 기존 코드 유지)

  // 로그인 함수
  const logIn = (payload) => {
    axios({
      method: 'post',
      url: 'http://127.0.0.1:8000/accounts/login/',
      data: payload
    })
    .then((res) => {
      // 토큰 로컬스토리지 저장
      const newToken = res.data.key
      localStorage.setItem('token', newToken)
      token.value = newToken
      
      // 유저 정보 가져오기 실행
      getUserInfo()
      
      router.push({ name: 'home' })
    })
    .catch((err) => {
      console.log('로그인 실패:', err)
      alert('로그인 실패')
    })
  }

  // 유저 정보 가져오기
  const getUserInfo = () => {
    const currentToken = localStorage.getItem('token')
    if (!currentToken) return

    axios({
      method: 'get',
      url: 'http://127.0.0.1:8000/accounts/user/',
      headers: { Authorization: `Token ${currentToken}` }
    })
    .then((res) => {
      console.log('유저 정보:', res.data)
      
      // 관리자 여부를 로컬스토리지에 저장 (문자열로 저장됨)
      if (res.data.is_superuser) {
        localStorage.setItem('isSuperuser', 'true')
      } else {
        localStorage.removeItem('isSuperuser') // 관리자 아니면 삭제
      }

      localStorage.setItem('username', res.data.username) // 유저 이름 저장

      // auth.js의 상태를 갱신해줌 (이래야 버튼이 뜸)
      updateLoginStatus()
    })
    .catch(err => console.log(err))
  }
  
  // 로그아웃 (참고용)
  const logOut = () => {
    localStorage.removeItem('token')
    localStorage.removeItem('isSuperuser')
    token.value = null
    updateLoginStatus() // 상태 갱신
    router.push({ name: 'home' })
  }

  return { token, logIn, getUserInfo, logOut }
})