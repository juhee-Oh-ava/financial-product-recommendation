<template>
  <div class="container mt-5" v-if="product">
    <div class="card shadow-sm border-0 mb-4 rounded-4 overflow-hidden">
      <div class="card-header bg-white p-4 d-flex justify-content-between align-items-center">
        <div>
          <span class="badge mb-2 rounded-pill px-3 py-2" :class="badgeColor">{{ typeName }}</span>
          <h2 class="fw-bold mb-0 text-brown">{{ product.fin_prdt_nm }}</h2>
          <p class="text-muted fs-5 mb-0 mt-1">{{ product.kor_co_nm }}</p>
        </div>

        <button @click="toggleLike" class="btn btn-like-custom rounded-circle shadow-sm p-0"
          :class="{ 'liked': isLiked }" title="관심 상품 등록">
          <div class="icon-wrapper d-flex align-items-center justify-content-center">
            <i :class="isLiked ? 'bi bi-star-fill' : 'bi bi-star'" class="fs-5"></i>
          </div>
        </button>
      </div>

      <div class="card-body p-4">
        <div class="row">
          <div class="col-md-6 mb-3">
            <strong class="text-brown">가입 방법</strong> <br>
            {{ product.join_way || '-' }}
          </div>
          <div class="col-md-6 mb-3" v-if="product.join_member">
            <strong class="text-brown">가입 대상</strong> <br>
            {{ product.join_member }}
          </div>
          <div class="col-12 mb-3">
            <strong class="text-brown">유의사항 / 설명</strong>
            <p class="text-secondary bg-light p-3 rounded mt-2">
              {{ product.etc_note || product.pnsn_kind_nm || '상세 설명이 없습니다.' }}
            </p>
          </div>
        </div>
      </div>
    </div>

    <h4 class="fw-bold mb-3 text-brown">금리 및 옵션 정보</h4>
    <div class="table-responsive rounded-4 shadow-sm overflow-hidden"
      v-if="product.options && product.options.length > 0">
      <table class="table table-hover table-bordered text-center align-middle mb-0 bg-white">
        <thead class="table-light">
          <tr>
            <th>유형</th>
            <th>기간 / 조건</th>
            <th>기본 금리 / 금액</th>
            <th>최고 우대 금리</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="option in product.options" :key="option.id">
            <template v-if="type === 'annuity'">
              <td>{{ option.pnsn_type_nm || '연금' }}</td>
              <td>{{ option.pnsn_recp_trm_nm || '-' }} ({{ option.paym_prd_nm }})</td>
              <td>{{ option.mon_paym_atm_nm }}</td>
              <td>{{ option.pnsn_recp_amt }}원</td>
            </template>

            <template v-else>
              <td>{{ option.intr_rate_type_nm }}</td>
              <td>{{ option.save_trm }}개월</td>
              <td class="text-primary fw-bold">{{ option.intr_rate }}%</td>
              <td class="text-danger fw-bold">{{ option.intr_rate2 }}%</td>
            </template>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-else class="alert alert-warning rounded-4 text-center">
      등록된 옵션 정보가 없습니다.
    </div>

    <div class="mt-5 text-center d-flex justify-content-center flex-wrap gap-3 pb-5">
      <button class="btn btn-outline-secondary px-4 rounded-pill" @click="router.go(-1)">
        목록으로
      </button>

      <button @click="toggleLike" class="btn rounded-pill px-4 fw-bold btn-like-bottom" :class="{ 'liked': isLiked }">
        <i :class="isLiked ? 'bi bi-star-fill' : 'bi bi-star'" class="me-1"></i>
        {{ isLiked ? '찜 취소' : '관심 상품' }}
      </button>

      <button @click="toggleJoin" class="btn rounded-pill px-5 fw-bold d-flex align-items-center transition-btn"
        :class="isJoined ? 'btn-secondary' : 'btn-join'">
        <span v-if="isJoined">가입 취소 ❌</span>
        <span v-else>가입하기 🚀</span>
      </button>
    </div>
  </div>

  <div v-else class="text-center mt-5 py-5">
    <div class="spinner-border text-brown" role="status"></div>
    <p class="mt-3 text-muted fw-bold">상품 정보를 도토리 까듯 가져오고 있어요... 🐿️</p>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCounterStore } from '@/stores/counter'
import axios from 'axios'

const route = useRoute()
const router = useRouter()
const store = useCounterStore()

const product = ref(null)
const isLiked = ref(false)
const isJoined = ref(false) // 가입 상태 변수

const { type, productId } = route.params

const typeName = computed(() => {
  if (type === 'deposit') return '정기예금'
  if (type === 'saving') return '적금'
  return '연금저축'
})

const badgeColor = computed(() => {
  if (type === 'deposit') return 'bg-success'
  if (type === 'saving') return 'bg-primary'
  return 'bg-warning text-dark'
})

const fetchProduct = () => {
  let url = ''
  const BASE_URL = 'http://127.0.0.1:8000/finances/api'

  if (type === 'deposit') url = `${BASE_URL}/deposit-products/${productId}/`
  else if (type === 'saving') url = `${BASE_URL}/saving-products/${productId}/`
  else if (type === 'annuity') url = `${BASE_URL}/annuity-products/${productId}/`

  axios.get(url)
    .then(res => {
      product.value = res.data
      checkLikeStatus()
    })
    .catch(err => {
      console.error('상세 정보 로드 실패:', err)
    })
}

// 가입 상태 확인 함수 (페이지 로드 시 실행)
const checkJoinStatus = () => {
  const token = localStorage.getItem('token')
  if (!token) return

  // 내 가입 목록을 가져와서 현재 상품이 있는지 확인
  axios.get('http://127.0.0.1:8000/finances/my-joined/', {
    headers: { Authorization: `Token ${token}` }
  })
    .then(res => {
      const myJoinedList = res.data
      // ID와 타입이 일치하는지 확인
      const exists = myJoinedList.some(item =>
        item.id == productId && item.type === type
      )
      isJoined.value = exists
    })
    .catch(err => console.error(err))
}

// 가입/취소 토글 함수
const toggleJoin = () => {
  const token = localStorage.getItem('token')
  if (!token) {
    if (confirm('로그인이 필요합니다. 로그인 페이지로 이동할까요?')) {
      router.push({ name: 'login' })
    }
    return
  }

  if (isJoined.value) {
    // 1. 이미 가입 상태면 -> 취소 요청 (DELETE)
    if (!confirm('정말 가입을 취소하시겠습니까? 😢')) return

    axios.delete(`http://127.0.0.1:8000/finances/join-cancel/${type}/${productId}/`, {
      headers: { Authorization: `Token ${token}` }
    })
      .then(() => {
        isJoined.value = false
        alert('가입이 취소되었습니다.')
      })
      .catch(err => console.error(err))

  } else {
    // 2. 미가입 상태면 -> 가입 요청 (POST)
    axios.post(`http://127.0.0.1:8000/finances/join/${type}/${productId}/`, {}, {
      headers: { Authorization: `Token ${token}` }
    })
      .then(res => {
        if (res.data.status === 'exist') {
          alert('이미 가입된 상품입니다.')
          isJoined.value = true
        } else {
          isJoined.value = true
          alert('가입이 완료되었습니다! 🎉')
        }
      })
      .catch(err => console.error(err))
  }
}
const checkLikeStatus = () => {
  const token = localStorage.getItem('token')
  if (!token) return

  axios.get('http://127.0.0.1:8000/finances/my-likes/', {
    headers: { Authorization: `Token ${token}` }
  })
    .then(res => {
      const myLikes = res.data
      const exists = myLikes.some(item =>
        item.id == productId && item.type === type
      )
      isLiked.value = exists
    })
    .catch(err => console.error(err))
}

const toggleLike = () => {
  const token = localStorage.getItem('token')
  if (!token) {
    if (confirm('로그인이 필요한 서비스입니다. 로그인 페이지로 이동할까요? 🐿️')) {
      router.push({ name: 'login' })
    }
    return
  }

  axios.post(`http://127.0.0.1:8000/finances/like/${type}/${productId}/`, {}, {
    headers: { Authorization: `Token ${token}` }
  })
    .then(res => {
      isLiked.value = res.data.liked
      if (isLiked.value) alert('관심 상품에 등록되었습니다! ⭐')
      else alert('관심 상품에서 해제되었습니다.')
    })
    .catch(err => {
      console.error(err)
      alert('오류가 발생했습니다.')
    })
}

onMounted(() => {
  fetchProduct()
  checkJoinStatus() // 가입 확인 추가
})
</script>

<style scoped>
.text-brown {
  color: #5D4037;
}

.card-header {
  border-bottom: 1px solid #f0f0f0;
}

:root {
  --star-color: #FFC107;
  --star-bg-hover: #FFF8E1;
}

.btn-like-custom {
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid #eee;
  background-color: white;
  color: #ccc;
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.btn-like-custom:not(.liked):hover {
  border-color: #FFC107;
  color: #FFC107;
  background-color: #FFF8E1;
  transform: translateY(-2px);
  box-shadow: 0 4px 10px rgba(255, 193, 7, 0.2) !important;
}

.btn-like-custom.liked {
  background-color: #FFC107;
  border-color: #FFC107;
  color: white;
  box-shadow: 0 6px 15px rgba(255, 193, 7, 0.3) !important;
}

.btn-like-custom.liked .icon-wrapper {
  animation: pulse 0.5s;
}

.btn-like-bottom {
  border: 2px solid #FFC107;
  color: #FFC107;
  background: white;
  transition: all 0.3s ease;
}

.btn-like-bottom:hover {
  background-color: #FFF8E1;
}

.btn-like-bottom.liked {
  background-color: #FFC107;
  color: white;
  box-shadow: 0 4px 10px rgba(255, 193, 7, 0.3);
}

/* 가입 버튼 스타일 */
.btn-join {
  background-color: #5D4037;
  color: white;
  border: none;
}

.btn-join:hover {
  background-color: #3E2723;
  transform: translateY(-2px);
  box-shadow: 0 4px 10px rgba(93, 64, 55, 0.3);
}

/* 가입 취소 상태일 때 (회색 버튼) */
.btn-secondary {
  background-color: #9E9E9E;
  border: none;
  color: white;
}

.btn-secondary:hover {
  background-color: #757575;
}

.transition-btn {
  transition: all 0.3s ease;
}

@keyframes pulse {
  0% {
    transform: scale(1);
  }

  50% {
    transform: scale(1.3);
  }

  100% {
    transform: scale(1);
  }
}
</style>