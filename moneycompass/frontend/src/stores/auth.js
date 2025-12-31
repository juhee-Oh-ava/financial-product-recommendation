import { ref } from 'vue'

// 토큰 존재 여부
export const isLogin = ref(!!localStorage.getItem('token'))

// 관리자 여부 (localStorage에 저장된 문자열 'true'를 불린으로 변환)
export const isSuperuser = ref(localStorage.getItem('isSuperuser') === 'true')

export const username = ref(localStorage.getItem('username') || '')

// 상태 업데이트 함수 (로그인/로그아웃 시 호출)
export const updateLoginStatus = () => {
  isLogin.value = !!localStorage.getItem('token')
  isSuperuser.value = localStorage.getItem('isSuperuser') === 'true'
  username.value = localStorage.getItem('username') || ''
}