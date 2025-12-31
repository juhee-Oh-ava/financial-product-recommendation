<template>
  <div class="container my-5 font-monospace">
    <div class="d-flex justify-content-between align-items-end mb-4 pb-3 border-bottom">
      <div>
        <h2 class="fw-bold text-dark">🗞️ 주식 뉴스 센터</h2>
        <p class="text-muted mb-0">네이버 실시간 검색 결과를 바탕으로 최신 뉴스를 제공합니다.</p>
      </div>
      <button @click="getNews" class="btn btn-sm btn-outline-secondary rounded-pill px-3">
        새로고침 🔄
      </button>
    </div>

    <div v-if="newsList.length > 0" class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <div class="table-responsive">
        <table class="table table-hover mb-0 align-middle">
          <thead class="bg-light">
            <tr class="text-center">
              <th scope="col" class="py-3" style="width: 75%">뉴스 제목 및 내용</th>
              <th scope="col" class="py-3" style="width: 25%">발행 일시</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(news, index) in newsList" :key="index" @click="openNews(news.link)" class="news-row">
              <td class="ps-4 py-4">
                <div class="fw-bold fs-5 mb-2 news-title" v-html="news.title"></div>
                <div class="small text-secondary text-truncate-2" v-html="news.description"></div>
              </td>
              <td class="text-center text-muted small">
                {{ formatDate(news.pub_date) }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
    
    <div v-else class="text-center py-5">
      <div class="spinner-border text-warning" role="status"></div>
      <p class="mt-3 text-muted">최신 뉴스를 가져오고 있습니다... 🌰</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const newsList = ref([])

const getNews = () => {
  // 리스트 페이지이므로 넉넉하게 30~50개를 가져옵니다.
  axios.get('http://127.0.0.1:8000/stocks/news/', { params: { count: 30 } })
    .then(res => {
      newsList.value = res.data
    })
    .catch(err => {
      console.error('뉴스 로드 실패:', err)
    })
}

const openNews = (url) => {
  window.open(url, '_blank')
}

const formatDate = (dateStr) => {
  const date = new Date(dateStr)
  return date.toLocaleString('ko-KR', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(getNews)
</script>

<style scoped>
.news-row {
  cursor: pointer;
  transition: background-color 0.2s;
}

.news-row:hover {
  background-color: #fffcf5; /* 연한 노란색 강조 */
}

.news-title {
  color: #333;
  line-height: 1.4;
}

/* 말줄임표 처리 */
.text-truncate-2 {
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
  overflow: hidden;
  line-height: 1.6;
}

.table thead th {
  border-bottom: 2px solid #eee;
  font-weight: 600;
  color: #666;
}
</style>