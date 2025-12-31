<template>
  <div class="container my-5 font-monospace">
    <h2 class="fw-bold mb-4">📈 금/은 가격 추이</h2>
    
    <div class="card p-4 mb-4 shadow-sm border-0 bg-light rounded-4">
      <div class="row g-3 align-items-end">
        
        <div class="col-md-4">
          <label class="form-label fw-bold">자산 선택</label>
          <div class="d-flex gap-2">
            <button @click="changeType('gold')" class="btn flex-grow-1"
              :class="commodityType === 'gold' ? 'btn-warning text-dark fw-bold' : 'btn-outline-secondary'">
              🥇 금 (Gold)
            </button>
            <button @click="changeType('silver')" class="btn flex-grow-1"
              :class="commodityType === 'silver' ? 'btn-secondary fw-bold' : 'btn-outline-secondary'">
              🥈 은 (Silver)
            </button>
          </div>
        </div>

        <div class="col-md-3">
          <label class="form-label fw-bold">시작일</label>
          <input type="date" v-model="startDate" class="form-control">
        </div>
        <div class="col-md-3">
          <label class="form-label fw-bold">종료일</label>
          <input type="date" v-model="endDate" class="form-control">
        </div>

        <div class="col-md-2">
          <button @click="fetchData" class="btn btn-primary w-100 fw-bold">
            조회하기 🔍
          </button>
        </div>
      </div>
    </div>

    <div class="card border-0 shadow-sm rounded-4 p-4" style="min-height: 500px;">
      <div v-if="chartData.labels && chartData.labels.length > 0" style="height: 400px;">
        <Line :data="chartData" :options="chartOptions" />
      </div>
      
      <div v-else class="d-flex flex-column justify-content-center align-items-center h-100 text-muted" style="min-height: 400px;">
        <div v-if="isLoading" class="spinner-border text-primary mb-3" role="status"></div>
        <span v-if="isLoading">데이터를 불러오는 중입니다...</span>
        <span v-else>표시할 데이터가 없습니다. 조회 버튼을 눌러보세요! 📉</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import { Line } from 'vue-chartjs'

// Chart.js 필수 요소 등록
ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend)

// 상태 변수
const commodityType = ref('gold')
const startDate = ref('')
const endDate = ref('')
const rawData = ref([])
const isLoading = ref(false)

// 차트 데이터 (computed로 반응형 처리)
const chartData = computed(() => {
  return {
    labels: rawData.value.map(item => item.date), // X축: 날짜
    datasets: [
      {
        label: commodityType.value === 'gold' ? '금 시세 (USD)' : '은 시세 (USD)',
        backgroundColor: commodityType.value === 'gold' ? '#FFD700' : '#C0C0C0',
        borderColor: commodityType.value === 'gold' ? '#FFD700' : '#C0C0C0',
        data: rawData.value.map(item => item.price), // Y축: 가격
        tension: 0.2, // 선을 약간 부드럽게
        pointRadius: 1, // 점 크기 작게 (데이터 많을 때 깔끔함)
        borderWidth: 2
      }
    ]
  }
})

// 차트 옵션
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { position: 'top' },
    tooltip: { mode: 'index', intersect: false }
  },
  scales: {
    x: { 
      grid: { display: false } // X축 그리드 숨김 (깔끔하게)
    },
    y: { 
      beginAtZero: false, // 가격 변동폭을 잘 보여주기 위해 0부터 시작 안 함
      grid: { color: '#f0f0f0' }
    }
  }
}

// 데이터 가져오기
const fetchData = async () => {
  isLoading.value = true
  try {
    const params = {
      type: commodityType.value,
      start_date: startDate.value,
      end_date: endDate.value
    }
    // 백엔드 주소 확인 (exchange 앱 URL)
    const response = await axios.get('http://127.0.0.1:8000/exchange/commodities/', { params })
    rawData.value = response.data
  } catch (error) {
    console.error('데이터 로드 실패:', error)
    alert('데이터를 가져오는데 실패했습니다. 엑셀 파일이 data 폴더에 있는지 확인해주세요!')
  } finally {
    isLoading.value = false
  }
}

// 자산 변경 함수
const changeType = (type) => {
  commodityType.value = type
  fetchData()
}

// 페이지 열리면 자동 실행
onMounted(() => {
  fetchData()
})
</script>