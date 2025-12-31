<template>
  <div class="container my-5 font-monospace">
    <div class="row justify-content-center">
      <div class="col-lg-10">
        <button @click="$router.back()" class="btn btn-outline-brown btn-sm mb-4">
          ← 목록으로 돌아가기
        </button>

        <div class="video-container shadow rounded-4 overflow-hidden mb-4">
          <iframe 
            :src="`https://www.youtube.com/embed/${$route.params.videoId}`" 
            frameborder="0" 
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
            allowfullscreen
          ></iframe>
        </div>

        <div class="video-info p-3" v-if="videoDetail">
          <h3 class="fw-bold text-brown mb-2" v-html="videoDetail.title"></h3>
          <div class="d-flex align-items-center text-muted mb-3">
            <span class="me-3">👤 {{ videoDetail.channelTitle }}</span>
            <span>📅 {{ formatDate(videoDetail.publishedAt) }}</span>
          </div>
          <hr>
          <p class="description text-secondary" style="white-space: pre-wrap;">
            {{ videoDetail.description }}
          </p>
        </div>
        
        <div v-else class="text-center py-5">
          <div class="spinner-border text-brown"></div>
          <p class="mt-2">영상 정보를 불러오는 중... 🌰</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

const route = useRoute()
const videoDetail = ref(null)

// 영상 상세 정보 가져오기 (이미 검색 결과에서 넘겨받지 못한 경우 대비)
const fetchVideoDetail = () => {
  const videoId = route.params.videoId
  axios({
    method: 'get',
    url: 'http://127.0.0.1:8000/stocks/youtube/detail/', // 백엔드에 상세용 API를 만들거나 검색 결과를 활용
    params: { videoId: videoId }
  })
  .then(res => {
    // 유튜브 API의 snippets 데이터를 가져와 할당
    if (res.data.items && res.data.items.length > 0) {
      videoDetail.value = res.data.items[0].snippet
    }
  })
  .catch(err => console.error(err))
}

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleDateString()
}

onMounted(() => {
  fetchVideoDetail()
})
</script>

<style scoped>
.video-container {
  position: relative;
  width: 100%;
  padding-bottom: 56.25%; /* 16:9 비율 유지 */
  height: 0;
}
.video-container iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}
.text-brown { color: #5D4037; }
.btn-outline-brown { color: #8D6E63; border-color: #8D6E63; }
.btn-outline-brown:hover { background-color: #8D6E63; color: white; }
.description {
  background-color: #f9f9f9;
  padding: 20px;
  border-radius: 10px;
  font-size: 0.95rem;
  max-height: 400px; 
  overflow-y: auto;
}
</style>