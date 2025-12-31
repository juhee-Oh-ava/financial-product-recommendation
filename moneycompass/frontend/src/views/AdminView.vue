<template>
  <div class="container my-5 font-monospace">
    <div class="card shadow-lg border-0 rounded-4 p-5 bg-white">
      <div class="text-center mb-5">
        <h2 class="fw-bold" style="color: #5D4037;">⚙️ 금융 데이터 관리자</h2>
        <p class="text-muted">금융감독원 API 및 로컬 JSON 데이터를 활용해 DB를 업데이트합니다.</p>
      </div>
      
      <div class="alert alert-danger text-center fw-bold mb-5" role="alert">
        ⚠️ 주의: 데이터 업데이트는 서버 성능에 따라 시간이 소요될 수 있습니다.
      </div>

      <div class="row g-4">
        <div class="col-md-3">
          <div class="card h-100 border-0 shadow-sm bg-light text-center p-4 hover-card">
            <h5 class="fw-bold mb-3">💰 정기예금</h5>
            <p class="small text-muted mb-4">Deposit Products</p>
            <button 
              @click="saveData('deposit')" 
              class="btn btn-primary w-100 rounded-pill fw-bold shadow-sm" 
              :disabled="loading.deposit"
            >
              <span v-if="loading.deposit" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading.deposit ? '저장 중...' : '데이터 업데이트' }}
            </button>
          </div>
        </div>

        <div class="col-md-3">
          <div class="card h-100 border-0 shadow-sm bg-light text-center p-4 hover-card">
            <h5 class="fw-bold mb-3">🏦 적금</h5>
            <p class="small text-muted mb-4">Saving Products</p>
            <button 
              @click="saveData('saving')" 
              class="btn btn-success w-100 rounded-pill fw-bold shadow-sm" 
              :disabled="loading.saving"
            >
              <span v-if="loading.saving" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading.saving ? '저장 중...' : '데이터 업데이트' }}
            </button>
          </div>
        </div>

        <div class="col-md-3">
          <div class="card h-100 border-0 shadow-sm bg-light text-center p-4 hover-card">
            <h5 class="fw-bold mb-3">👵 연금저축</h5>
            <p class="small text-muted mb-4">Annuity Products</p>
            <button 
              @click="saveData('annuity')" 
              class="btn btn-warning text-white w-100 rounded-pill fw-bold shadow-sm" 
              :disabled="loading.annuity"
            >
              <span v-if="loading.annuity" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading.annuity ? '저장 중...' : '데이터 업데이트' }}
            </button>
          </div>
        </div>

        <div class="col-md-3">
          <div class="card h-100 border-0 shadow-sm bg-light text-center p-4 hover-card" style="border: 2px dashed #5D4037 !important;">
            <h5 class="fw-bold mb-3">👥 유저/추천</h5>
            <p class="small text-muted mb-4">JSON Dummy Data</p>
            <button 
              @click="saveData('dummy')" 
              class="btn btn-dark w-100 rounded-pill fw-bold shadow-sm" 
              :disabled="loading.dummy"
            >
              <span v-if="loading.dummy" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading.dummy ? '생성 중...' : '더미데이터 생성' }}
            </button>
          </div>
        </div>
      </div>

      <transition name="fade">
        <div v-if="message" class="mt-5 alert alert-success text-center fw-bold shadow-sm">
          ✅ {{ message }}
        </div>
      </transition>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useCounterStore } from '@/stores/counter'

const store = useCounterStore()
const message = ref('')

const loading = ref({
  deposit: false,
  saving: false,
  annuity: false,
  dummy: false
})

const saveData = (type) => {
  const urls = {
    deposit: 'http://127.0.0.1:8000/finances/save_deposit_products/',
    saving: 'http://127.0.0.1:8000/finances/save_saving_products/',
    annuity: 'http://127.0.0.1:8000/finances/save_annuity_saving_products/',
    dummy: 'http://127.0.0.1:8000/finances/save_user_and_product_data/'
  }

  if (!confirm('데이터를 업데이트하시겠습니까? (시간이 소요될 수 있습니다)')) return

  loading.value[type] = true
  message.value = ''

  axios({
    method: 'get',
    url: urls[type],
    headers: {
      Authorization: `Token ${store.token}`
    }
  })
  .then((res) => {
    // 백엔드 응답 메시지 표시
    message.value = res.data.message
  })
  .catch((err) => {
    console.error(err)
    if (err.response && err.response.status === 403) {
      alert('관리자 권한이 없거나 토큰이 만료되었습니다. 👮‍♂️')
    } else {
      alert('데이터 요청 중 오류가 발생했습니다. 서버 상태를 확인하세요.')
    }
  })
  .finally(() => {
    loading.value[type] = false
  })
}
</script>

<style scoped>
.hover-card {
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.hover-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 15px 30px rgba(0,0,0,0.12) !important;
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.5s ease;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
</style>