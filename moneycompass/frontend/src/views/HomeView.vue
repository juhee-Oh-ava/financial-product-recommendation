<template>
  <div class="pb-5 home-container position-relative overflow-hidden">
    <div class="deco-acorn acorn-lg rotate-left" style="top: 5%; left: 5%;"></div>
    <div class="deco-acorn rotate-right" style="top: 15%; right: 10%;"></div>
    <div class="deco-acorn acorn-sm" style="top: 45%; left: 15%;"></div>
    <div class="deco-acorn acorn-lg rotate-right" style="bottom: 10%; left: 5%;"></div>
    <div class="deco-acorn rotate-left" style="bottom: 20%; right: 5%;"></div>

    <section class="hero-section rounded-5 mb-5 mx-3 position-relative z-1 overflow-hidden">
      <div class="bg-circle"></div>
      <div class="container py-5 position-relative z-2">
        <div class="row align-items-center" style="min-height: 500px;">
          <div class="col-md-7 ps-md-5 mb-5 mb-md-0">
            <span class="badge rounded-pill bg-white text-warning fw-bold px-3 py-2 mb-3 shadow-sm">
              Money Compass
            </span>
            <h1 class="display-4 fw-bold mb-4 text-dark" style="line-height: 1.3;">
              금융 생활의<br>길잡이, <span style="color: #FF8A65;">MoneyCompass</span>
            </h1>
            <p class="lead text-secondary mb-5">
              복잡한 금융 상품, 이제 헤매지 마세요.<br>
              머니컴퍼스와 함께 도토리 모으듯 시작해봐요!
            </p>

            <div class="d-flex flex-wrap gap-3">
              <RouterLink :to="{ name: 'RecommendView' }" class="btn btn-dark btn-lg rounded-pill px-5 shadow-sm">
                맞춤 금융 상품 비교하기
              </RouterLink>

              <RouterLink :to="{ name: 'chatbot' }"
                class="btn btn-chatbot-custom btn-lg rounded-pill px-5 shadow-sm d-flex align-items-center gap-2">
                <span>토리 챗봇에게 묻기</span>
                <span style="font-size: 1.2rem;">💬</span>
              </RouterLink>
            </div>
          </div>

          <div class="col-md-5 text-center">
            <ToriMascot />
          </div>
        </div>
      </div>
    </section>

    <section class="container mb-5 z-1 position-relative">
      <div class="text-center mb-5">
        <h2 class="fw-bold fs-1">나의 일상 속 유용한<br>금융 서비스를 만듭니다</h2>
      </div>

      <div class="row g-4">
        <div class="col-md-4">
          <div class="service-card p-4 h-100 d-flex flex-column justify-content-between pointer-card"
            style="background-color: #F8F9FA;" @click="$router.push({ name: 'products' })">
            <div class="mb-4 z-2">
              <h4 class="fw-bold mb-2">금융 상품 찾기</h4>
              <p class="text-muted">어려운 금리 비교는<br>제가 도와드릴게요</p>
            </div>
            <div class="ui-mockup bg-white p-3 rounded-4 shadow-sm z-2 mt-auto">
              <div class="d-flex justify-content-between mb-2">
                <span class="small text-muted">도토리 저금통</span>
                <span class="small fw-bold text-primary">예상 모으기</span>
              </div>
              <div class="fs-5 fw-bold mb-1">420,000원</div>
              <div class="progress" style="height: 6px;">
                <div class="progress-bar bg-warning" style="width: 70%"></div>
              </div>
            </div>
          </div>
        </div>

        <div class="col-md-4">
          <div class="service-card p-4 h-100 d-flex flex-column justify-content-between text-white pointer-card"
            style="background-color: #90CAF9;" @click="$router.push({ name: 'exchange' })">
            <div class="mb-4 z-2">
              <h4 class="fw-bold mb-2">환율 계산기</h4>
              <p class="opacity-75">여행 갈 때 필수!<br>실시간 환율 확인</p>
            </div>
            <div class="ui-mockup bg-white text-dark p-3 rounded-4 shadow-sm text-center mt-auto z-2">
              <div class="d-flex align-items-center justify-content-center gap-2 mb-2">
                <span class="fs-2">🇺🇸</span> ↔ <span class="fs-2">🇰🇷</span>
              </div>
              <div class="fw-bold">1 USD = 1,320 KRW</div>
              <button class="btn btn-sm btn-primary rounded-pill mt-2 w-100">계산하기</button>
            </div>
          </div>
        </div>

        <div class="col-md-4">
          <div class="service-card p-4 h-100 d-flex flex-column justify-content-between pointer-card"
            style="background-color: #FCE4EC;" @click="$router.push({ name: 'bank-map' })">
            <div class="mb-4 z-2">
              <h4 class="fw-bold mb-2">은행 찾기 & 지도</h4>
              <p class="text-muted">내 주변 은행 위치를<br>한눈에 확인하세요</p>
            </div>
            <div class="ui-mockup bg-white p-3 rounded-4 shadow-sm z-2 mt-auto">
              <div class="d-flex align-items-center gap-2 mb-2">
                <div class="bg-warning rounded-circle d-flex align-items-center justify-content-center"
                  style="width: 30px; height: 30px;">
                  <span style="font-size: 1.2rem;">🌰</span>
                </div>
                <div class="bg-light rounded-3 px-2 py-1 small">도토리 어디에 숨길까?</div>
              </div>
              <div class="d-flex align-items-center gap-2 justify-content-end">
                <div class="bg-dark text-white rounded-3 px-2 py-1 small">가까운 은행 위치 찾기!</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <div class="container mt-5 pt-5 font-monospace">
      <div class="popular-section p-5 rounded-5 shadow-sm mb-5">
        <div class="d-flex align-items-center justify-content-between mb-5">
          <div>
            <h3 class="fw-bold text-brown mb-1">🔥 지금 가장 핫한 상품</h3>
            <p class="text-muted mb-0 small">머니컴퍼스 이용자들이 가장 많이 선택했어요!</p>
          </div>
          <span class="badge bg-acorn-dark px-3 py-2 rounded-pill">TOP 3</span>
        </div>

        <div class="row g-4">
          <div v-if="popularProducts.length === 0" class="col-12 text-center py-5">
            <div class="spinner-grow text-warning mb-3" role="status"></div>
            <p class="text-muted">인기 데이터를 수집 중입니다... 🐿️</p>
          </div>

          <div v-for="(product, index) in popularProducts" :key="index" class="col-md-4">
            <div class="hot-card p-4 h-100" @click="goDetail(product)">
              <div :class="['rank-tag', `rank-${index + 1}`]">
                {{ index + 1 }}
              </div>
              <div class="card-content">
                <div class="bank-label mb-2">{{ product.kor_co_nm }}</div>
                <h5 class="product-title mb-3">{{ product.fin_prdt_nm }}</h5>
                <div class="benefit-box p-3 rounded-4 mb-3">
                  <div class="small text-muted mb-1">최고 금리</div>
                  <div class="h4 fw-bold text-danger mb-0">
                    {{ product.options?.[0]?.intr_rate2 || '?' }}%
                  </div>
                </div>
                <div class="text-end">
                  <span class="view-btn">상세보기 🧭</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <section class="container my-5 text-center">
      <div class="video-promo-card p-5 shadow-sm rounded-5 overflow-hidden position-relative">
        <div class="deco-icon">📺</div>
        <div class="position-relative z-index-1">
          <h3 class="fw-bold mb-3 display-6" style="color: #2C3E50;">
            📊 전문가들의 종목 분석이 궁금하다면?
          </h3>
          <p class="text-secondary mb-4 fs-5">
            유튜브 최신 주식 영상을 실시간으로 검색하고<br>
            나에게 필요한 투자 인사이트를 찾아보세요.
          </p>
          <RouterLink :to="{ name: 'StockVideoView' }"
            class="btn btn-video-custom text-white btn-lg rounded-pill px-5 py-3 fw-bold shadow">
            분석 영상 보러가기
          </RouterLink>
        </div>
      </div>
    </section>

    <div class="container my-5 font-monospace">
      <h2 class="fw-bold mb-4">오늘의 뉴스</h2>
      <div class="row g-4">
        <div class="col-lg-5">
          <div v-if="newsList.length > 0"
            class="main-news-card position-relative shadow-sm rounded-4 overflow-hidden h-100">
            <div class="news-bg-overlay p-4 d-flex flex-column justify-content-end h-100">
              <h3 class="fw-bold text-white mb-3" v-html="newsList[0].title"></h3>
              <p class="text-white-50 small mb-0 text-truncate-3" v-html="newsList[0].description"></p>
              <a :href="newsList[0].link" target="_blank" class="stretched-link"></a>
            </div>
          </div>
          <div class="mt-2 p-3 bg-light rounded-4 d-flex justify-content-between align-items-center shadow-sm">
            <span class="fw-bold">Date</span>
            <div class="text-end">
              <div class="fw-bold">{{ todayDate }}</div>
              <div class="small text-muted">{{ todayDay }}</div>
            </div>
          </div>
        </div>

        <div class="col-lg-7">
          <div class="news-list-container ps-lg-4">
            <div v-for="(news, index) in newsList.slice(1, 4)" :key="index"
              class="news-item py-3 border-bottom position-relative">
              <div class="d-flex justify-content-between align-items-start mb-2">
                <h5 class="fw-bold mb-2 news-title text-truncate-2" v-html="news.title"></h5>
                <small class="text-muted">{{ formatDate(news.pub_date) }}</small>
              </div>
              <p class="small text-secondary text-truncate-2 mb-0" v-html="news.description"></p>
              <a :href="news.link" target="_blank" class="stretched-link"></a>
            </div>
            <div class="mt-4 text-end">
              <RouterLink :to="{ name: 'StockNewsListView' }" class="btn btn-link text-decoration-none text-muted p-0">
                전체 뉴스 보기 +
              </RouterLink>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import ToriMascot from '@/components/ToriMascot.vue'
import { useRouter } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

const router = useRouter()
const newsList = ref([])
const popularProducts = ref([])

const fetchPopularProducts = () => {
  axios.get('http://127.0.0.1:8000/finances/popular-products/')
    .then(res => {
      if (res.data) popularProducts.value = res.data
    })
    .catch(err => console.error('인기 상품 로드 실패:', err))
}

const goDetail = (product) => {
  router.push({
    name: 'product-detail',
    params: { type: product.type, productId: product.id }
  })
}

const getNews = () => {
  axios.get('http://127.0.0.1:8000/stocks/news/', { params: { count: 4 } })
    .then(res => newsList.value = res.data)
    .catch(err => console.error(err))
}

const formatDate = (dateStr) => {
  const date = new Date(dateStr)
  return `${date.getFullYear()}.${String(date.getMonth() + 1).padStart(2, '0')}.${String(date.getDate()).padStart(2, '0')}`
}

const todayDate = computed(() => formatDate(new Date()))
const todayDay = computed(() => new Date().toLocaleDateString('en-US', { weekday: 'long' }))

onMounted(() => {
  getNews()
  fetchPopularProducts()
})
</script>

<style scoped>
/* [폰트 설정] */
h1, h2, h3, h4, h5 { font-family: 'Jua', sans-serif; }

/* [히어로 섹션] */
.hero-section {
  background-color: #FFF9C4;
  position: relative;
  overflow: hidden;
}
.bg-circle {
  position: absolute;
  top: -40%;
  right: -15%;
  width: 700px;
  height: 700px;
  background-color: #FFF176;
  opacity: 0.4;
  border-radius: 50%;
  z-index: 0;
}

/* [서비스 카드] */
.service-card {
  border-radius: 28px;
  transition: all 0.3s ease;
  min-height: 380px;
  border: none;
}
.service-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
}

/* [인기 상품 섹션] */
.popular-section {
  background: linear-gradient(135deg, #fffaf3 0%, #fff 100%);
  border: 1px solid #f3e5f5;
}
.hot-card {
  background: white;
  border-radius: 24px;
  border: 1px solid #eee;
  position: relative;
  cursor: pointer;
  transition: all 0.4s ease;
}
.hot-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 15px 30px rgba(93, 64, 55, 0.1);
  border-color: #FFD54F;
}
.rank-tag {
  position: absolute;
  top: 15px;
  right: 15px;
  width: 30px;
  height: 30px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: bold;
}
.rank-1 { background: #FFD700; }
.rank-2 { background: #C0C0C0; }
.rank-3 { background: #CD7F32; }

/* [버튼 커스텀] */
.btn-chatbot-custom {
  background-color: #FDF5E6;
  border: 2px solid #5D4037;
  color: #5D4037;
  font-weight: bold;
}
.btn-chatbot-custom:hover {
  background-color: #5D4037;
  color: white;
}
.btn-video-custom { background-color: #4E342E; border: none; }
.btn-video-custom:hover { background-color: #3E2723; }

/* [뉴스 섹션] */
.main-news-card {
  min-height: 400px;
  background: linear-gradient(135deg, #FFD54F 0%, #F57F17 100%);
}
.news-bg-overlay {
  background: linear-gradient(to top, rgba(0, 0, 0, 0.8) 0%, transparent 70%);
}

/* [데코 요소] */
.deco-acorn {
  position: absolute;
  font-size: 2rem;
  opacity: 0.3;
  z-index: 0;
}
.acorn-lg { font-size: 4rem; }
.acorn-sm { font-size: 1.5rem; }
.deco-icon {
  position: absolute;
  font-size: 15rem;
  bottom: -40px;
  right: -20px;
  opacity: 0.05;
  transform: rotate(-10deg);
}
</style>