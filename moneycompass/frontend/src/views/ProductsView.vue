<template>
  <div class="container my-5">
    
    <div class="row g-4">
      <div class="col-lg-3">
        <div class="card border-0 shadow-sm p-4 sticky-top" style="top: 20px; z-index: 10;">
          <h5 class="fw-bold mb-4 text-brown">🔍 상세 검색</h5>
          
          <div class="mb-4">
            <label class="form-label small text-muted fw-bold">검색어</label>
            <div class="input-group">
              <span class="input-group-text bg-white border-end-0">
                <i class="bi bi-search text-muted"></i>
              </span>
              <input 
                type="text" 
                class="form-control border-start-0 ps-0" 
                v-model="searchKeyword" 
                placeholder="은행명 또는 상품명"
              >
            </div>
          </div>

          <div class="mb-4">
            <label class="form-label small text-muted fw-bold">은행 선택</label>
            <select class="form-select" v-model="selectedBank">
              <option value="전체">모든 은행 보기</option>
              <option v-for="bank in bankList" :key="bank" :value="bank">
                {{ bank }}
              </option>
            </select>
          </div>

          <button 
            class="btn btn-outline-secondary w-100 rounded-pill btn-sm"
            @click="resetFilters"
          >
            🔄 필터 초기화
          </button>
        </div>
      </div>

      <div class="col-lg-9">
        
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-center mb-4 gap-3">
          <h2 class="fw-bold mb-0">금융 상품 조회 💰</h2>
          
          <div class="custom-tab-container p-1 rounded-pill bg-light d-inline-flex">
            <button 
              class="tab-item rounded-pill px-4 py-2 fw-bold text-decoration-none border-0 bg-transparent"
              :class="{ 'active': currentTab === 'deposit' }"
              @click="currentTab = 'deposit'"
            >
              정기예금
            </button>
            <button 
              class="tab-item rounded-pill px-4 py-2 fw-bold text-decoration-none border-0 bg-transparent"
              :class="{ 'active': currentTab === 'saving' }"
              @click="currentTab = 'saving'"
            >
              적금
            </button>
            <button 
              class="tab-item rounded-pill px-4 py-2 fw-bold text-decoration-none border-0 bg-transparent"
              :class="{ 'active': currentTab === 'annuity' }"
              @click="currentTab = 'annuity'"
            >
              연금저축
            </button>
          </div>
        </div>

        <div v-if="loading" class="text-center w-100 py-5 mt-5">
          <div class="spinner-border text-brown" role="status"></div>
          <p class="mt-2 text-muted">상품 정보를 불러오는 중입니다...</p>
        </div>

        <div v-else>
          <div class="row row-cols-1 row-cols-md-2 row-cols-xl-3 g-4">
            <div class="col" v-for="product in filteredProductList" :key="product.id">
              <div class="card h-100 shadow-sm border-0 hover-card rounded-4">
                <div class="card-body p-4 d-flex flex-column">
                  <div class="d-flex justify-content-between align-items-start mb-3">
                    <span class="badge bg-light text-secondary border">{{ product.kor_co_nm }}</span>
                    <span class="badge" :class="badgeColor">{{ tabName }}</span>
                  </div>
                  
                  <h5 class="card-title fw-bold mb-3 text-truncate-2" style="min-height: 3.2rem;">
                    {{ product.fin_prdt_nm }}
                  </h5>
                  
                  <div class="bg-gray-50 p-3 rounded-3 mt-auto">
                    <div v-if="currentTab === 'annuity'">
                       <small class="text-muted d-block mb-1">연금 유형</small>
                       <div class="fw-bold text-dark">{{ product.pnsn_kind_nm || '정보 없음' }}</div>
                    </div>
                    <div v-else>
                       <div class="d-flex justify-content-between align-items-center mb-2">
                         <span class="small text-muted">최고 금리</span>
                         <span class="fs-5 fw-bold text-danger">{{ getMaxRate(product) }}</span>
                       </div>
                       <div class="d-flex justify-content-between align-items-center border-top pt-2">
                         <span class="small text-muted">기본 (12개월)</span>
                         <span class="fw-bold text-brown">{{ getBaseRate(product) }}</span>
                       </div>
                    </div>
                  </div>

                  <button class="btn w-100 mt-3 rounded-pill fw-bold" :class="btnColor" @click="goDetail(product.id)">
                    상세보기
                  </button>
                </div>
              </div>
            </div>
          </div>

          <div v-if="filteredProductList.length === 0" class="text-center py-5 bg-light rounded-4 mt-2">
            <div class="fs-1 mb-2">🤔</div>
            <p class="text-muted fw-bold">검색 결과가 없습니다.</p>
            <p class="small text-muted">다른 은행이나 검색어를 입력해 보세요.</p>
            <button class="btn btn-sm btn-outline-brown rounded-pill px-4" @click="resetFilters">
              전체 목록 보기
            </button>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()

// --- 상태 변수 ---
const currentTab = ref('deposit')
const loading = ref(false)
const selectedBank = ref('전체')    // 은행 필터
const searchKeyword = ref('')       // 검색어 필터

// 데이터 저장소
const depositProducts = ref([])
const savingProducts = ref([])
const annuityProducts = ref([])

// 은행 리스트
const bankList = [
  '우리은행', '한국스탠다드차타드은행', '대구은행', '부산은행', 
  '광주은행', '제주은행', '전북은행', '경남은행', '중소기업은행', 
  '한국산업은행', '국민은행', '신한은행', '농협은행', '하나은행', 
  '수협은행', '주식회사 케이뱅크', '주식회사 카카오뱅크', '토스뱅크 주식회사'
]

// --- Computed ---
const currentTabProducts = computed(() => {
  if (currentTab.value === 'deposit') return depositProducts.value
  if (currentTab.value === 'saving') return savingProducts.value
  if (currentTab.value === 'annuity') return annuityProducts.value
  return []
})

// 필터링 로직 (은행 필터 + 검색어 필터 동시 적용)
const filteredProductList = computed(() => {
  let list = currentTabProducts.value

  // 1. 은행 필터
  if (selectedBank.value !== '전체') {
    list = list.filter(p => p.kor_co_nm.includes(selectedBank.value))
  }

  // 2. 검색어 필터 (상품명 OR 은행명)
  if (searchKeyword.value.trim() !== '') {
    const keyword = searchKeyword.value.trim().toLowerCase()
    list = list.filter(p => 
      p.fin_prdt_nm.toLowerCase().includes(keyword) || 
      p.kor_co_nm.toLowerCase().includes(keyword)
    )
  }

  return list
})

// UI 헬퍼
const badgeColor = computed(() => {
  if (currentTab.value === 'deposit') return 'bg-success bg-opacity-10 text-success'
  if (currentTab.value === 'saving') return 'bg-primary bg-opacity-10 text-primary'
  return 'bg-warning bg-opacity-10 text-dark'
})

const btnColor = computed(() => {
  if (currentTab.value === 'deposit') return 'btn-outline-success'
  if (currentTab.value === 'saving') return 'btn-outline-primary'
  return 'btn-outline-warning text-dark'
})

const tabName = computed(() => {
  if (currentTab.value === 'deposit') return '예금'
  if (currentTab.value === 'saving') return '적금'
  return '연금'
})

// 금리 추출 함수
const getMaxRate = (product) => {
  if (!product.options || product.options.length === 0) return '-'
  const rates = product.options.map(opt => opt.intr_rate2).filter(r => r != null)
  if (rates.length === 0) return '-'
  return Math.max(...rates) + '%'
}

const getBaseRate = (product) => {
  if (!product.options || product.options.length === 0) return '-'
  const option12 = product.options.find(opt => opt.save_trm === "12")
  if (option12) return option12.intr_rate + '%'
  return product.options[0].intr_rate + '%'
}

// 필터 초기화
const resetFilters = () => {
  selectedBank.value = '전체'
  searchKeyword.value = ''
}

// --- API ---
const fetchProducts = (tab) => {
  if (tab === 'deposit' && depositProducts.value.length > 0) return
  if (tab === 'saving' && savingProducts.value.length > 0) return
  if (tab === 'annuity' && annuityProducts.value.length > 0) return

  loading.value = true
  const BASE_URL = 'http://127.0.0.1:8000/finances/api'
  let url = ''

  if (tab === 'deposit') url = `${BASE_URL}/deposit-products/`
  else if (tab === 'saving') url = `${BASE_URL}/saving-products/`
  else if (tab === 'annuity') url = `${BASE_URL}/annuity-products/`

  axios.get(url)
    .then(res => {
      if (tab === 'deposit') depositProducts.value = res.data
      else if (tab === 'saving') savingProducts.value = res.data
      else if (tab === 'annuity') annuityProducts.value = res.data
    })
    .catch(err => console.error(err))
    .finally(() => loading.value = false)
}

const goDetail = (id) => {
  router.push({ 
    name: 'product-detail', 
    params: { type: currentTab.value, productId: id } 
  })
}

// 탭 변경 감지
watch(currentTab, (newTab) => {
  // 탭 바뀌면 필터는 유지할지, 초기화할지 결정 (여기선 유지)
  fetchProducts(newTab)
})

onMounted(() => {
  fetchProducts('deposit')
})
</script>

<style scoped>
.text-brown { color: #5D4037; }
.text-truncate-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.bg-gray-50 { background-color: #f9fafb; }
.btn-outline-brown { color: #5D4037; border-color: #5D4037; }
.btn-outline-brown:hover { background-color: #5D4037; color: white; }

/* 예쁜 탭 스타일 (Segmented Control) */
.custom-tab-container {
  background-color: #f1f3f5; /* 회색 배경 */
}

.tab-item {
  color: #868e96;
  transition: all 0.2s ease;
}

.tab-item:hover {
  color: #495057;
}

.tab-item.active {
  background-color: white !important; /* 활성 시 흰색 배경 */
  color: #212529; /* 진한 글자색 */
  box-shadow: 0 2px 5px rgba(0,0,0,0.08); /* 살짝 그림자 */
  transform: scale(1.02);
}

/* 카드 호버 */
.hover-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.hover-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0,0,0,0.1) !important;
}
</style>