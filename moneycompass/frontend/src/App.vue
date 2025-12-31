<template>
  <div class="app-container font-monospace">
    <header class="sticky-top">
      <nav class="navbar navbar-expand-xl navbar-light bg-white shadow-sm py-3">
        <div class="container-fluid px-lg-5">
          
          <RouterLink class="navbar-brand fw-bold d-flex align-items-center gap-2" :to="{ name: 'home' }">
            <span style="font-size: 1.5rem;">🧭</span>
            <span style="color: #5D4037; letter-spacing: -0.5px;">Money Compass</span>
          </RouterLink>

          <button class="navbar-toggler border-0" type="button" data-bs-toggle="collapse" data-bs-target="#navbarContent">
            <span class="navbar-toggler-icon"></span>
          </button>

          <div class="collapse navbar-collapse" id="navbarContent">
            <ul class="navbar-nav ms-auto mb-2 mb-lg-0 align-items-center gap-xl-3 gap-lg-2">
              
              <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle" 
                  href="#" 
                  id="navbarDropdown" 
                  role="button" 
                  data-bs-toggle="dropdown" 
                  aria-expanded="false"
                  :class="{ 'active-link': $route.name === 'products' || $route.name === 'RecommendView' }">
                  예적금 비교
                </a>
                <ul class="dropdown-menu border-0 shadow-sm" aria-labelledby="navbarDropdown">
                  <li><RouterLink class="dropdown-item" :to="{ name: 'products' }">단순 상품 비교</RouterLink></li>
                  <li><RouterLink class="dropdown-item" :to="{ name: 'RecommendView' }">맞춤 상품 추천</RouterLink></li>
                </ul>
              </li>

              <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle" href="#" id="stockDropdown" role="button" data-bs-toggle="dropdown" aria-expanded="false">
                  주식 정보
                </a>
                <ul class="dropdown-menu border-0 shadow-sm" aria-labelledby="stockDropdown">
                  <li><RouterLink :to="{ name: 'StockNewsListView' }" class="dropdown-item py-2">주식 뉴스</RouterLink></li>
                  <li><RouterLink :to="{ name: 'StockVideoView' }" class="dropdown-item py-2">주식 종목 정보</RouterLink></li>
                </ul>
              </li>

              <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle" href="#" id="financeDropdown" role="button" data-bs-toggle="dropdown" aria-expanded="false">
                  금융 정보
                </a>
                <ul class="dropdown-menu border-0 shadow-sm" aria-labelledby="financeDropdown">
                  <li><RouterLink :to="{ name: 'CommodityView' }" class="dropdown-item py-2">원자재(금/은)</RouterLink></li>
                  <li><RouterLink :to="{ name: 'exchange' }" class="dropdown-item py-2">환율</RouterLink></li>
                </ul>
              </li>

              <li class="nav-item">
                <RouterLink class="nav-link" :to="{ name: 'bank-map' }" active-class="active-link">은행 지도</RouterLink>
              </li>
              <li class="nav-item">
                <RouterLink class="nav-link" :to="{ name: 'PostListView' }" active-class="active-link">커뮤니티</RouterLink>
              </li>
              
              <li class="nav-item d-none d-xl-block text-muted mx-2">|</li>

              <template v-if="!isLogin">
                <li class="nav-item">
                  <RouterLink :to="{ name: 'login' }" class="btn btn-sm btn-outline-dark rounded-pill px-3">로그인</RouterLink>
                </li>
                <li class="nav-item">
                  <RouterLink :to="{ name: 'signup' }" class="btn btn-sm btn-warning rounded-pill px-3 fw-bold shadow-sm" style="background-color: #FFCCBC; border: none; color: #5D4037;">회원가입</RouterLink>
                </li>
              </template>

              <template v-else>
                <li class="nav-item d-none d-xxl-block">
                  <span class="text-brown fw-bold small">안녕하세요, {{ username }}님! 🐿️</span>
                </li>
                <li class="nav-item">
                  <RouterLink :to="{ name: 'mypage' }" class="nav-link" active-class="active-link">마이페이지</RouterLink>
                </li>
                <li class="nav-item" v-if="isSuperuser">
                  <RouterLink :to="{ name: 'AdminView' }" class="btn btn-danger btn-sm text-white fw-bold me-1">
                    ⚙️ 관리자
                  </RouterLink>
                </li>
                <li class="nav-item">
                  <button @click="logOut" class="btn btn-sm btn-outline-danger rounded-pill px-3">로그아웃</button>
                </li>
              </template>

            </ul>
          </div>
        </div>
      </nav>
    </header>

    <main class="main-content flex-grow-1">
      <RouterView @login-success="handleLoginSuccess" />
    </main>

    <footer class="bg-light py-5 mt-5">
      <div class="container text-center text-muted">
        <p class="mb-1">Money Compass &copy; 2025</p>
        <p class="small">금융 생활의 길잡이, MoneyCompass와 함께하세요 🐿️</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { onMounted, watch } from 'vue' 
import { RouterLink, RouterView, useRouter } from 'vue-router'
import { useCounterStore } from '@/stores/counter'
import { isLogin, isSuperuser, username, updateLoginStatus } from '@/stores/auth'
import axios from 'axios'

const router = useRouter()
const store = useCounterStore()

const fetchUserInfo = (token) => {
  if (!token) return
  axios({
    method: 'get',
    url: 'http://127.0.0.1:8000/accounts/user/',
    headers: { Authorization: `Token ${token}` }
  })
  .then(res => {
    localStorage.setItem('username', res.data.username)
    if (res.data.is_superuser) {
      localStorage.setItem('isSuperuser', 'true')
    } else {
      localStorage.removeItem('isSuperuser')
    }
    updateLoginStatus()
  })
  .catch((err) => {
    console.log('유저 정보 로드 실패:', err.response)
  })
}

const logOut = () => {
  if (!confirm('로그아웃 하시겠습니까?')) return
  const token = localStorage.getItem('token')
  
  axios({
    method: 'post',
    url: 'http://127.0.0.1:8000/accounts/logout/',
    headers: { Authorization: `Token ${token}` }
  })
  .finally(() => {
    localStorage.removeItem('token')
    localStorage.removeItem('isSuperuser')
    localStorage.removeItem('username')
    updateLoginStatus()
    alert('로그아웃 되었습니다. 🐿️')
    router.push({ name: 'home' })
  })
}

const handleLoginSuccess = () => {
  updateLoginStatus()
  fetchUserInfo(localStorage.getItem('token'))
}

watch(isLogin, (newValue) => {
  if (newValue) {
    fetchUserInfo(localStorage.getItem('token'))
  }
})

onMounted(() => {
  updateLoginStatus()
  if (isLogin.value) {
    fetchUserInfo(localStorage.getItem('token'))
  }
})
</script>

<style scoped>
.app-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #FFFDFB;
}

.text-brown { color: #5D4037; }
.navbar-brand { font-family: 'Jua', sans-serif; }

.nav-link {
  font-family: 'Noto Sans KR', sans-serif;
  color: #757575 !important;
  font-weight: 500;
  padding-left: 0.75rem !important;
  padding-right: 0.75rem !important;
  transition: color 0.3s ease;
}

.nav-link:hover { color: #FF8A65 !important; }
.active-link { color: #3E2723 !important; font-weight: 700; }

/* 🖥️ 데스크톱(1200px 이상) 호버 효과 및 레이아웃 최적화 */
@media (min-width: 1200px) {
  .nav-item.dropdown:hover .dropdown-menu {
    display: block;
    animation: slideDown 0.3s ease-in-out; 
  }
  
  .dropdown-menu { margin-top: 0; }
}

/* 좁은 화면에서 폰트 사이즈 미세 조절 */
@media (max-width: 1400px) {
  .nav-link { font-size: 0.9rem; padding-left: 0.5rem !important; padding-right: 0.5rem !important; }
}

@keyframes slideDown {
  from { opacity: 0; transform: translateY(15px); }
  to { opacity: 1; transform: translateY(0); }
}

.dropdown-menu {
  border: none;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
  border-radius: 12px;
}

.dropdown-item {
  padding: 8px 20px;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.dropdown-item:hover {
  background-color: #FFF3E0;
  color: #E64A19;
}
</style>