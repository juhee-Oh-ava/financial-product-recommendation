<template>
  <div class="exchange-container container mt-5">
    
    <div class="text-center mb-5">
      <h1 class="display-4 fw-bold" style="color: #5D4037;">환율 계산기</h1>
      <p class="lead text-muted">실시간 환율을 계산해봐요!</p>
    </div>

    <div class="row justify-content-center">
      <div class="col-lg-8">
        <div class="card shadow-lg border-0 rounded-4 overflow-hidden" style="background-color: #FFF3E0;">
          <div class="card-body p-5">
            
            <div class="mb-4">
              <label class="form-label fw-bold text-dark">어떤 화폐로 계산할까요?</label>
              <select v-model="selectedCurrency" class="form-select form-select-lg rounded-pill shadow-sm" style="border: 2px solid #FFCCBC;">
                <option value="USD">🇺🇸 미국 달러 (USD)</option>
                <option value="EUR">🇪🇺 유로 (EUR)</option>
                <option value="JPY">🇯🇵 일본 엔 (JPY)</option>
                <option value="CNY">🇨🇳 중국 위안 (CNY)</option>
              </select>
            </div>

            <div class="row g-3 align-items-center">
              
              <div class="col-md-5">
                <div class="input-group input-group-lg">
                  <span class="input-group-text bg-white border-0 fw-bold text-primary">{{ selectedCurrency }}</span>
                  <input 
                    type="number" 
                    class="form-control border-0 shadow-sm text-end fw-bold" 
                    v-model="foreignAmount" 
                    @input="calculateToKRW"
                    placeholder="0"
                  >
                </div>
              </div>

              <div class="col-md-2 text-center">
                <div class="d-inline-flex align-items-center justify-content-center bg-white rounded-circle shadow-sm" style="width: 50px; height: 50px;">
                  <span class="fs-4 text-muted">↔</span>
                </div>
              </div>

              <div class="col-md-5">
                <div class="input-group input-group-lg">
                  <span class="input-group-text bg-white border-0 fw-bold text-dark">KRW</span>
                  <input 
                    type="number" 
                    class="form-control border-0 shadow-sm text-end fw-bold" 
                    v-model="krwAmount" 
                    @input="calculateToForeign"
                    placeholder="0"
                  >
                </div>
              </div>

            </div>

            <div class="mt-5 text-center p-4 bg-white rounded-4 shadow-sm">
              <p class="text-muted mb-1">현재 적용 환율</p>
              <h3 class="fw-bold text-danger mb-0">
                1 {{ selectedCurrency }} = {{ currentRate }} 원
              </h3>
            </div>

          </div>
        </div>
      </div>
    </div>

    <div class="text-center mt-5 position-relative">
      <div class="deco-acorn acorn-lg rotate-left" style="top: -20px; left: 30%;"></div>
      <div class="deco-acorn acorn-sm rotate-right" style="top: 10px; right: 30%;"></div>
      <div style="transform: scale(0.8);">
        <ToriMascot />
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue' // 👈 onMounted 추가
import axios from 'axios' // 👈 axios 추가
import ToriMascot from '@/components/ToriMascot.vue'

// 선택된 통화 (기본값 USD)
const selectedCurrency = ref('USD')

// 입력 금액
const foreignAmount = ref(0)
const krwAmount = ref(0)

// 초기값 0으로 설정
const exchangeRates = ref({
  USD: 0,
  EUR: 0,
  JPY: 0,
  CNY: 0
})

// ⚠️ 수정 포인트: ref 변수 내부에 접근할 땐 .value가 꼭 필요합니다!
const currentRate = computed(() => {
  return exchangeRates.value[selectedCurrency.value] // 👈 .value 추가
})

// 계산 로직 (외화 -> 원화)
const calculateToKRW = () => {
  if (currentRate.value) {
    krwAmount.value = Math.round(foreignAmount.value * currentRate.value)
  }
}

// 계산 로직 (원화 -> 외화)
const calculateToForeign = () => {
  if (currentRate.value && currentRate.value > 0) {
    foreignAmount.value = (krwAmount.value / currentRate.value).toFixed(2)
  }
}

// 통화가 바뀌면 다시 계산
watch(selectedCurrency, () => {
  calculateToKRW()
})

// 컴포넌트 켜질 때 백엔드에 요청
onMounted(async () => {
  try {
    // 백엔드 주소 확인 (exchange 앱의 get_rates 경로)
    const res = await axios.get('http://127.0.0.1:8000/exchange/get_rates/')
    
    // 백엔드에서 받은 데이터가 비어있지 않다면 적용
    if (res.data) {
      exchangeRates.value = res.data
      console.log("환율 로딩 완료:", exchangeRates.value)
      
      // 로딩 완료 후 기본 계산 한번 실행 (선택사항)
      calculateToKRW()
    }
  } catch (error) {
    console.error("환율 로딩 실패:", error)
    // 실패 시 기본값 (비상용)
    exchangeRates.value = { USD: 1400, EUR: 1500, JPY: 9, CNY: 190 } 
  }
})
</script>

<style scoped>
/* 입력창 포커스 시 테두리 색상 변경 */
.form-control:focus, .form-select:focus {
  box-shadow: none;
  border: 2px solid #FFAB91 !important;
}
</style>