<template>
  <div class="container my-5 font-monospace">
    <div class="text-center mb-5">
      <h2 class="fw-bold text-brown">📺 주식 종목 분석 영상</h2>
      <p class="text-muted">궁금한 종목의 최신 전망을 유튜브 영상으로 확인해보세요. 🐿️</p>
    </div>

    <div class="row justify-content-center mb-5">
      <div class="col-md-8">
        <div class="input-group shadow-sm border-brown rounded-pill overflow-hidden">
          <input 
            v-model="searchQuery" 
            @keyup.enter="fetchYoutubeVideos"
            type="text" 
            class="form-control border-0 ps-4" 
            placeholder="예: 삼성전자 전망, 나스닥 분석, 에코프로비엠"
          >
          <button @click="fetchYoutubeVideos" class="btn btn-brown px-4 text-white">
            검색
          </button>
        </div>
      </div>
    </div>

    <div v-if="isLoading" class="text-center py-5">
      <div class="spinner-border text-brown" role="status"></div>
      <p class="mt-3">도토리가 영상을 찾아오고 있어요... 🌰</p>
    </div>

    <div v-else-if="videos.length > 0" class="row g-4">
      <div v-for="video in videos" :key="video.id.videoId" class="col-md-6 col-lg-4">
        <div class="card h-100 border-0 shadow-sm video-card" @click="goToVideo(video.id.videoId)">
          <div class="position-relative">
            <img :src="video.snippet.thumbnails.high.url" class="card-img-top" alt="thumbnail">
            <div class="play-overlay">▶</div>
          </div>
          <div class="card-body">
            <h6 class="fw-bold mb-2 text-truncate-2" v-html="video.snippet.title"></h6>
            <div class="d-flex align-items-center">
              <span class="text-muted small">👤 {{ video.snippet.channelTitle }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-else-if="isSearched" class="text-center py-5">
      <div class="display-1 mb-3">🐿️💨</div>
      <h5>검색 결과가 없습니다.</h5>
      <p class="text-muted">다른 종목명이나 검색어를 입력해보세요!</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const searchQuery = ref('')
const videos = ref([])
const isLoading = ref(false)
const isSearched = ref(false)

const fetchYoutubeVideos = () => {
  if (!searchQuery.value.trim()) {
    alert('검색어를 입력해주세요! 🌰')
    return
  }

  isLoading.value = true
  isSearched.value = true

  // 백엔드 Django API 호출
  axios({
    method: 'get',
    url: 'http://127.0.0.1:8000/stocks/youtube/',
    params: { q: searchQuery.value }
  })
  .then(res => {
    // Youtube Data API 응답 파싱
    videos.value = res.data.items
    isLoading.value = false
  })
  .catch(err => {
    console.error(err)
    isLoading.value = false
    alert('유튜브 API 호출 중 오류가 발생했습니다.')
  })
}

// 상세 페이지(유튜브) 이동
const goToVideo = (videoId) => {
  // 라우터를 통해 상세 페이지로 이동 (videoId를 파라미터로 전달)
  router.push({
    name: 'VideoDetailView',
    params: { videoId: videoId }
  })
}
</script>

<style scoped>
.text-brown { color: #5D4037; }
.btn-brown { background-color: #8D6E63; }
.border-brown { border: 2px solid #8D6E63; }

.video-card {
  cursor: pointer;
  transition: transform 0.3s ease;
  border-radius: 15px;
  overflow: hidden;
}
.video-card:hover {
  transform: translateY(-8px);
}

.play-overlay {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: rgba(141, 110, 99, 0.8);
  color: white;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  opacity: 0;
  transition: opacity 0.3s ease;
}
.video-card:hover .play-overlay {
  opacity: 1;
}

.text-truncate-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>