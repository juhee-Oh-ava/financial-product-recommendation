<template>
  <div class="container my-5 font-monospace">
    
    <div class="d-flex justify-content-between align-items-end mb-4 border-bottom pb-3">
      <div>
        <h2 class="fw-bold text-brown mb-1">🏦 내 가입 상품 분석</h2>
        <p class="text-muted mb-0">가입한 상품들의 금리를 비교하고 상세 정보를 확인하세요.</p>
      </div>
      <button @click="router.back()" class="btn btn-outline-secondary rounded-pill btn-sm">
        뒤로가기 ↩️
      </button>
    </div>

    <div v-if="joinedProducts.length > 0" class="row g-4">
      
      <div class="col-lg-4">
        <div class="card border-0 shadow-sm h-100 bg-white rounded-4 overflow-hidden">
          <div class="card-header bg-white border-bottom p-3">
            <div class="d-flex justify-content-between align-items-center">
              <h5 class="fw-bold text-brown mb-0">📋 상품 목록</h5>
              <button 
                v-if="selectedProduct" 
                @click="resetSelection" 
                class="btn btn-sm btn-brown text-white rounded-pill px-3"
              >
                전체 비교 보기 📊
              </button>
            </div>
          </div>
          
          <div class="list-group list-group-flush scrollable-list">
            <button 
              v-for="product in joinedProducts" 
              :key="product.id"
              @click="selectProduct(product)"
              class="list-group-item list-group-item-action p-3 border-bottom"
              :class="{ 'active-item': selectedProduct?.id === product.id }"
            >
              <div class="d-flex justify-content-between align-items-center mb-1">
                <span class="badge rounded-pill border" 
                  :class="selectedProduct?.id === product.id ? 'bg-white text-brown' : 'bg-light text-dark'">
                  {{ product.kor_co_nm }}
                </span>
                <span v-if="isMaxRate(product)" class="badge bg-danger rounded-pill">🔥 최고금리</span>
              </div>
              <h6 class="fw-bold mb-1" :class="{'text-brown': selectedProduct?.id === product.id}">
                {{ product.fin_prdt_nm }}
              </h6>
              <div class="d-flex justify-content-between small text-muted mt-2">
                <span>기본 {{ getRate(product, 'intr_rate') }}%</span>
                <span class="fw-bold text-danger">최고 {{ getRate(product, 'intr_rate2') }}%</span>
              </div>
            </button>
          </div>
        </div>
      </div>

      <div class="col-lg-8">
        
        <div v-if="!selectedProduct" class="row g-3 mb-4">
          <div class="col-md-6">
            <div class="card border-0 shadow-sm bg-danger bg-opacity-10 rounded-4">
              <div class="card-body d-flex align-items-center">
                <div class="fs-1 me-3">🔥</div>
                <div>
                  <div class="text-danger fw-bold small">최고 금리 상품</div>
                  <h6 class="fw-bold mb-0 text-truncate">{{ stats.max.name }}</h6>
                  <span class="h4 fw-bold text-danger">{{ stats.max.rate }}%</span>
                </div>
              </div>
            </div>
          </div>
          <div class="col-md-6">
            <div class="card border-0 shadow-sm bg-primary bg-opacity-10 rounded-4">
              <div class="card-body d-flex align-items-center">
                <div class="fs-1 me-3">💧</div>
                <div>
                  <div class="text-primary fw-bold small">최저 금리 상품</div>
                  <h6 class="fw-bold mb-0 text-truncate">{{ stats.min.name }}</h6>
                  <span class="h4 fw-bold text-primary">{{ stats.min.rate }}%</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="card border-0 shadow-sm p-4 bg-white rounded-4 mb-4">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <h5 class="fw-bold text-brown mb-0">
              {{ selectedProduct ? `'${selectedProduct.fin_prdt_nm}' 금리 상세` : '📊 전체 상품 금리 비교' }}
            </h5>
            <span class="badge bg-light text-muted border">
              {{ selectedProduct ? '단일 조회 모드' : '전체 비교 모드' }}
            </span>
          </div>
          
          <div class="chart-container" style="position: relative; height: 400px; width: 100%;">
            <canvas id="rateChart"></canvas>
          </div>
        </div>

        <div v-if="selectedProduct" class="card border-0 shadow-sm p-4 bg-acorn-light rounded-4">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <h5 class="fw-bold text-brown mb-1">{{ selectedProduct.fin_prdt_nm }}</h5>
              <p class="text-muted small mb-0">{{ selectedProduct.etc_note || '특이사항 정보가 없습니다.' }}</p>
            </div>
            <div class="d-flex gap-2">
              <button @click="goDetail(selectedProduct)" class="btn btn-brown rounded-pill text-white shadow-sm">
                상세 정보 페이지
              </button>
              <button @click="cancelJoin(selectedProduct.id)" class="btn btn-outline-danger rounded-pill bg-white">
                가입 해지
              </button>
            </div>
          </div>
        </div>

      </div>
    </div>

    <div v-else class="text-center py-5 bg-white rounded-4 border border-dashed mt-4">
      <div class="fs-1 mb-3">📝</div>
      <h5 class="fw-bold text-muted">아직 가입한 상품이 없습니다.</h5>
      <RouterLink :to="{ name: 'RecommendView' }" class="btn btn-cta-green rounded-pill px-4 py-2 fw-bold shadow-sm mt-3">
        상품 추천 받으러 가기 🚀
      </RouterLink>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted, computed, nextTick } from 'vue'
import axios from 'axios'
import Chart from 'chart.js/auto'
import { useRouter } from 'vue-router'

const router = useRouter()
const joinedProducts = ref([])
const selectedProduct = ref(null) // 현재 선택된 상품
let chartInstance = null

// 1. 최고/최저 금리 계산 (Computed)
const stats = computed(() => {
  if (joinedProducts.value.length === 0) return { max: { rate: 0, name: '-' }, min: { rate: 0, name: '-' } }
  
  // intr_rate2(우대금리) 기준으로 정렬
  const sorted = [...joinedProducts.value].sort((a, b) => getRate(b, 'intr_rate2') - getRate(a, 'intr_rate2'))
  
  const max = sorted[0]
  const min = sorted[sorted.length - 1]

  return {
    max: { name: max.fin_prdt_nm, rate: getRate(max, 'intr_rate2') },
    min: { name: min.fin_prdt_nm, rate: getRate(min, 'intr_rate2') }
  }
})

// 2. 가입 상품 목록 조회
const fetchJoinedProducts = async () => {
  const token = localStorage.getItem('token')
  try {
    const res = await axios.get('http://127.0.0.1:8000/finances/my-joined/', {
      headers: { Authorization: `Token ${token}` }
    })
    joinedProducts.value = res.data
    
    if (joinedProducts.value.length > 0) {
      nextTick(() => renderChart())
    }
  } catch (err) {
    console.error(err)
  }
}

// 3. 상품 선택 (차트 갱신)
const selectProduct = (product) => {
  // 이미 선택된 거 누르면 해제, 아니면 선택
  if (selectedProduct.value?.id === product.id) {
    resetSelection()
  } else {
    selectedProduct.value = product
    renderChart() // 차트 다시 그리기
  }
}

const resetSelection = () => {
  selectedProduct.value = null
  renderChart()
}

// 4. 차트 그리기 (핵심 로직 수정)
const renderChart = () => {
  const ctx = document.getElementById('rateChart')
  if (!ctx) return
  if (chartInstance) chartInstance.destroy()

  // 표시할 데이터 결정 (선택된 게 있으면 그것만, 없으면 전체)
  const dataToRender = selectedProduct.value ? [selectedProduct.value] : joinedProducts.value

  const labels = dataToRender.map(p => {
    // 단일 보기면 전체 이름, 전체 보기면 말줄임
    return selectedProduct.value ? p.fin_prdt_nm : (p.fin_prdt_nm.length > 8 ? p.fin_prdt_nm.substring(0,8)+'...' : p.fin_prdt_nm)
  })

  const baseRates = dataToRender.map(p => getRate(p, 'intr_rate'))
  const maxRates = dataToRender.map(p => getRate(p, 'intr_rate2'))

  chartInstance = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels,
      datasets: [
        {
          label: '기본 금리 (%)',
          data: baseRates,
          backgroundColor: 'rgba(93, 64, 55, 0.7)',
          borderRadius: 6,
          borderSkipped: false,
          // 단일 조회 시 막대 두께 조절
          maxBarThickness: selectedProduct.value ? 60 : 30 
        },
        {
          label: '최고 우대 금리 (%)',
          data: maxRates,
          backgroundColor: 'rgba(255, 112, 67, 0.8)',
          borderRadius: 6,
          borderSkipped: false,
          maxBarThickness: selectedProduct.value ? 60 : 30
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: 'top' },
        tooltip: {
          callbacks: {
            title: (context) => {
              // 전체 보기 모드에서 툴팁엔 풀네임 표시
              const idx = context[0].dataIndex
              return dataToRender[idx].fin_prdt_nm
            }
          }
        }
      },
      scales: {
        y: { 
          beginAtZero: true,
          grid: { borderDash: [2, 4], color: '#e0e0e0' },
          title: { display: true, text: '금리 (%)' }
        },
        x: {
          grid: { display: false }
        }
      }
    }
  })
}

// 헬퍼 함수
const getRate = (product, key) => {
  if (!product.options || product.options.length === 0) return 0
  const opt = product.options.find(o => o.save_trm === "12") || product.options[0]
  return opt[key] || 0
}

const isMaxRate = (product) => {
  if (!stats.value.max.rate) return false
  return getRate(product, 'intr_rate2') === stats.value.max.rate
}

const cancelJoin = (productId) => {
  if (!confirm('정말 해지하시겠습니까? 😢')) return
  const token = localStorage.getItem('token')
  axios.delete(`http://127.0.0.1:8000/finances/products/${productId}/join/`, {
    headers: { Authorization: `Token ${token}` }
  })
  .then(() => {
    alert('해지되었습니다.')
    selectedProduct.value = null // 선택 초기화
    fetchJoinedProducts()
  })
  .catch(err => console.error(err))
}

const goDetail = (product) => {
  router.push({
    name: 'product-detail',
    params: { type: product.type || 'deposit', productId: product.id }
  })
}

onMounted(() => {
  fetchJoinedProducts()
})
</script>

<style scoped>
.text-brown { color: #5D4037; }
.btn-brown { background-color: #5D4037; color: white; border: none; }
.btn-brown:hover { background-color: #4E342E; color: white; }
.bg-acorn-light { background-color: #EFEBE9; }

/* 리스트 스크롤 영역 */
.scrollable-list {
  max-height: 500px;
  overflow-y: auto;
}

/* 리스트 아이템 스타일 */
.list-group-item {
  border-left: 4px solid transparent;
  transition: all 0.2s;
  cursor: pointer;
}
.list-group-item:hover {
  background-color: #f8f9fa;
}

/* 선택된 아이템 하이라이트 */
.active-item {
  background-color: #EFEBE9 !important; /* 연한 갈색 배경 */
  border-left: 4px solid #5D4037 !important; /* 왼쪽 갈색 포인트 */
}

.btn-cta-green {
  background-color: #4CAF50;
  color: white;
  transition: transform 0.2s;
}
.btn-cta-green:hover {
  background-color: #388E3C;
  transform: translateY(-2px);
  color: white;
}

.border-dashed {
    border-style: dashed !important;
    border-width: 2px !important;
}
</style>