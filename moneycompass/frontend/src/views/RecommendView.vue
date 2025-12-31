<script setup>
  import { ref, onMounted, computed } from 'vue'
  import { useRouter } from 'vue-router'
  import axios from 'axios'

  const router = useRouter()
  const userInfo = ref({})
  const recommendedProducts = ref([])
  const isLoading = ref(true) // 로딩 상태

  // 필수 정보가 누락되었는지 확인하는 Computed 속성
  const isInsufficientInfo = computed(() => {
    // userInfo가 아직 로드 안 됐으면 false 처리
    if (!userInfo.value) return false
    // 나이, 연봉, 성향 중 하나라도 없으면 true 반환
    return !userInfo.value.age || !userInfo.value.salary_range || !userInfo.value.personality
  })

  // 상세 페이지 이동
  const goDetail = (product) => {
    router.push({
      name: 'product-detail',
      params: { 
        type: product.type,    
        productId: product.id
      }
    })
  }

  // 회원정보 수정 페이지로 이동 (라우터 이름은 프로젝트 설정에 맞춰 수정하세요)
  const goProfileUpdate = () => {
    router.push({ name: 'mypage' }) 
  }

  const fetchRecommendation = () => {
    const token = localStorage.getItem('token')
    isLoading.value = true // 로딩 시작

    axios({
      method: 'get',
      url: 'http://127.0.0.1:8000/accounts/user/',
      headers: { Authorization: `Token ${token}` }
    })
    .then(res => {
      userInfo.value = res.data
      
      // 정보가 부족하면 추천 API를 호출하지 않고 로딩 종료 (바로 안내창 띄우기 위함)
      // 만약 정보가 없어도 추천을 돌려야 한다면 이 조건을 빼세요.
      if (!userInfo.value.age || !userInfo.value.salary_range) {
          console.log('정보 부족으로 추천 로직 건너뜀')
          return null
      }

      // 추천 로직 API 호출
      return axios({
        method: 'get',
        url: 'http://127.0.0.1:8000/finances/recommend/', 
        headers: { Authorization: `Token ${token}` }
      })
    })
    .then(res => {
      if (res) {
        console.log('추천 데이터 확인:', res.data)
        recommendedProducts.value = res.data.products || []
      }
    })
    .catch(err => console.error('에러 발생:', err))
    .finally(() => {
      isLoading.value = false // 성공하든 실패하든 로딩 종료
    })
  }

  onMounted(fetchRecommendation)
</script>

<template>
  <div class="container my-5 font-monospace">
    <div class="card border-0 shadow-sm p-5 mb-5 bg-acorn-light">
      <h2 class="fw-bold text-brown mb-3">🐿️ {{ userInfo.username }}님을 위한 맞춤 분석</h2>
      <div class="d-flex gap-3 flex-wrap">
        <div class="info-badge" :class="{ 'bg-warning text-dark': !userInfo.personality }">
          # {{ userInfo.personality || '성향 입력필요' }}
        </div>
        <div class="info-badge" :class="{ 'bg-warning text-dark': !userInfo.age }">
          # {{ userInfo.age ? userInfo.age + '세' : '나이 입력필요' }}
        </div>
        <div class="info-badge" :class="{ 'bg-warning text-dark': !userInfo.salary_range }">
          # {{ userInfo.salary_range ? '연봉 ' + userInfo.salary_range : '연봉 입력필요' }}
        </div>
      </div>
    </div>

    <h4 class="fw-bold mb-4">🌰 도토리를 불려줄 추천 상품</h4>
    
    <div class="row g-4">
      <div v-if="isLoading" class="col-12 text-center py-5">
        <div class="spinner-border text-warning mb-3" role="status"></div>
        <p class="text-muted">사용자 정보를 바탕으로 최적의 상품을 매칭 중입니다...</p>
      </div>

      <div v-else-if="isInsufficientInfo" class="col-12 text-center py-5">
        <div class="empty-state-box p-5 rounded-4 border bg-white shadow-sm">
            <div class="fs-1 mb-3">📝</div>
            <h4 class="fw-bold text-brown mb-2">더 정확한 추천을 위해 정보가 필요해요!</h4>
            <p class="text-muted mb-4">
              나이, 연봉, 투자 성향 정보를 입력하시면<br>
              딱 맞는 금융 상품을 찾아드릴게요.
            </p>
            <button @click="goProfileUpdate" class="btn btn-cta-green rounded-pill px-4 py-2 fw-bold shadow-sm">
              내 정보 입력하러 가기 👉
            </button>
        </div>
      </div>

      <div v-else-if="recommendedProducts.length === 0" class="col-12 text-center py-5">
        <div class="fs-1 mb-2">🤔</div>
        <p class="text-muted">조건에 맞는 상품을 찾지 못했어요.</p>
      </div>

      <div v-else v-for="(product, index) in recommendedProducts" :key="index" class="col-md-6 col-lg-4">
        <div class="card h-100 border-0 shadow-sm hover-card rounded-4 overflow-hidden">
          <div class="card-body p-4">
            <div class="d-flex justify-content-between align-items-start mb-3">
              <span class="badge rounded-pill bg-acorn-dark">{{ product.kor_co_nm }}</span>
              <span class="text-warning fw-bold">추천 {{ index + 1 }}위</span>
            </div>
            <h5 class="fw-bold mb-2">{{ product.fin_prdt_nm }}</h5>
            <p class="text-muted small mb-4 text-truncate-2">{{ product.etc_note || '상세 정보를 확인하세요.' }}</p>
            
            <div class="d-grid">
              <button @click="goDetail(product)" class="btn btn-brown rounded-pill btn-sm">상세보기 🧭</button>
            </div>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<style scoped>
/* 기존 스타일 유지 */
.bg-acorn-light { background-color: #FDF5E6; border-radius: 20px; }
.bg-acorn-dark { background-color: #5D4037; color: white; }
.text-brown { color: #5D4037; }
.btn-brown { background-color: #5D4037; color: white; border: none; }
.btn-brown:hover { background-color: #4E342E; color: white; }

/* 정보 입력 유도 버튼 스타일 (초록색 포인트) */
.btn-cta-green {
    background-color: #4caf50; 
    color: white; 
    border: none;
    transition: all 0.3s ease;
}
.btn-cta-green:hover {
    background-color: #43a047;
    transform: translateY(-2px);
}

.info-badge {
  background: white;
  padding: 8px 18px;
  border-radius: 50px;
  font-size: 0.9rem;
  font-weight: bold;
  color: #8D6E63;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.hover-card {
  transition: transform 0.3s ease;
  border: 1px solid #F5F5F5 !important;
}
.hover-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 30px rgba(0,0,0,0.1) !important;
}

.text-truncate-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* 빈 상태 박스 스타일 */
.empty-state-box {
    max-width: 500px;
    margin: 0 auto;
}
</style>