<template>
  <div class="container my-5 font-monospace">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-brown">🐿️ 도토리 게시판</h2>
      <RouterLink :to="{ name: 'PostCreateView' }" class="btn btn-brown text-white rounded-pill px-4">
        글쓰기 (10🌰 획득!)
      </RouterLink>
    </div>

    <div class="card border-0 shadow-sm">
      <table class="table table-hover mb-0">
        <thead class="bg-light">
          <tr>
            <th class="ps-4">번호</th>
            <th>제목</th>
            <th>작성자</th>
            <th>좋아요</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="post in posts" :key="post.id" @click="$router.push({ name: 'PostDetailView', params: { id: post.id }})" style="cursor: pointer;">
            <td class="ps-4">{{ post.id }}</td>
            <td class="fw-bold">{{ post.title }}</td>
            <td>{{ post.username }}</td>
            <td>❤️ {{ post.like_count }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const posts = ref([])
const fetchPosts = () => {
  axios.get('http://127.0.0.1:8000/posts/')
    .then(res => posts.value = res.data)
}
onMounted(fetchPosts)
</script>

<style scoped>
.text-brown { color: #5D4037; }
.btn-brown { background-color: #8D6E63; border: none; }
</style>