<template>
  <div class="container my-5 font-monospace">
    <div class="card border-0 shadow-sm p-4 mx-auto" style="max-width: 800px;">
      <h3 class="fw-bold text-brown mb-4">📝 도토리 모으기 (글쓰기)</h3>
      <div class="mb-3">
        <label class="form-label fw-bold">제목</label>
        <input v-model="title" type="text" class="form-control" placeholder="제목을 입력하세요">
      </div>
      <div class="mb-4">
        <label class="form-label fw-bold">내용</label>
        <textarea v-model="content" class="form-control" rows="10"></textarea>
      </div>
      <div class="d-flex justify-content-end gap-2">
        <button @click="$router.back()" class="btn btn-outline-secondary rounded-pill px-4">취소</button>
        <button @click="createPost" class="btn btn-brown text-white rounded-pill px-4">등록하기 🌰</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const title = ref('')
const content = ref('')
const router = useRouter()

const createPost = () => {
  const token = localStorage.getItem('token')
  axios({
    method: 'post',
    url: 'http://127.0.0.1:8000/posts/',
    data: { title: title.value, content: content.value },
    headers: { Authorization: `Token ${token}` }
  })
  .then(() => {
    alert('도토리 10개가 적립되었습니다! 🌰')
    router.push({ name: 'PostListView' })
  })
}
</script>