<template>
  <div class="container my-5 font-monospace">
    <div v-if="post" class="card border-0 shadow-sm p-4">
      
      <div v-if="!isEditing">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <span class="badge bg-apricot text-dark px-3 rounded-pill">자유게시판</span>
          <div class="d-flex gap-2">
            <template v-if="post.username === currentUserUsername">
              <button @click="isEditing = true" class="btn btn-sm btn-outline-primary rounded-pill">수정</button>
              <button @click="deletePost" class="btn btn-sm btn-outline-danger rounded-pill">삭제</button>
            </template>
            <button @click="router.back()" class="btn btn-sm btn-outline-secondary rounded-pill">뒤로가기</button>
          </div>
        </div>
        
        <h2 class="fw-bold text-brown mb-3">{{ post.title }}</h2>
        
        <div class="d-flex justify-content-between text-muted small border-bottom pb-3 mb-4">
          <div>
            <span class="me-3">👤 {{ post.username || '익명의 다람쥐' }}</span>
            <span>📅 {{ new Date(post.created_at).toLocaleString() }}</span>
          </div>
          <div>
            <span class="me-2">❤️ {{ post.like_users?.length || 0 }}</span>
          </div>
        </div>

        <div class="post-content mb-5" style="min-height: 200px; line-height: 1.8; white-space: pre-wrap;">
          {{ post.content }}
        </div>
      </div>

      <div v-else class="mb-5">
        <h4 class="fw-bold text-brown mb-4">게시글 수정 중... 🐿️</h4>
        <div class="mb-3">
          <label class="form-label small fw-bold text-muted">제목</label>
          <input v-model="editTitle" class="form-control fw-bold" placeholder="제목을 입력하세요">
        </div>
        <div class="mb-4">
          <label class="form-label small fw-bold text-muted">내용</label>
          <textarea v-model="editContent" class="form-control" rows="10" placeholder="내용을 입력하세요"></textarea>
        </div>
        <div class="text-end">
          <button @click="updatePost" class="btn btn-success rounded-pill px-4 me-2">저장</button>
          <button @click="isEditing = false" class="btn btn-secondary rounded-pill px-4">취소</button>
        </div>
      </div>

      <div v-if="!isEditing" class="text-center border-top pt-4 mb-5">
        <button 
          @click="toggleLike" 
          class="btn rounded-pill px-4 shadow-sm transition-btn" 
          :class="isLiked ? 'btn-danger text-white' : 'btn-outline-secondary'"
        >
          <span v-if="isLiked">❤️ 좋아요 </span>
          <span v-else>🤍 좋아요</span>
        </button>
      </div>

      <div class="comment-section border-top pt-4">
        <h5 class="fw-bold mb-4 text-brown">댓글 {{ post.comments?.length || 0 }}</h5>
        
        <div class="mb-4">
          <div class="input-group">
            <textarea v-model="commentContent" class="form-control border-end-0" placeholder="따뜻한 댓글은 작성자에게 큰 힘이 됩니다! 🐿️" rows="2"></textarea>
            <button @click="createComment" class="btn btn-brown text-white px-4 border-start-0">등록</button>
          </div>
        </div>

        <div v-for="comment in post.comments" :key="comment.id" class="border-bottom py-3">
          <div class="d-flex justify-content-between mb-2">
            <div>
              <span class="fw-bold small text-brown">👤 {{ comment.username }}</span>
              <span class="text-muted ms-2" style="font-size: 0.7rem;">{{ new Date(comment.created_at).toLocaleString() }}</span>
            </div>
            
            <button @click="toggleCommentLike(comment.id)" class="btn btn-sm p-0 border-0">
              <span :class="comment.like_users?.includes(currentUserId) ? 'text-danger' : 'text-muted'">
                {{ comment.like_users?.includes(currentUserId) ? '❤️' : '🤍' }} {{ comment.like_count || 0 }}
              </span>
            </button>
          </div>
          <p class="mb-0 small text-secondary">{{ comment.content }}</p>
        </div>

        <p v-if="!post.comments?.length" class="text-center text-muted py-5">
          아직 댓글이 없네요. 첫 번째 도토리를 남겨보세요! 🌰
        </p>
      </div>
    </div>
    
    <div v-else class="text-center py-5">
      <div class="spinner-border text-brown" role="status"></div>
      <p class="mt-3">도토리를 찾는 중...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'

const route = useRoute()
const router = useRouter()

const post = ref(null)
const currentUserId = ref(null) 
const currentUserUsername = ref(null)
const currentUserNickname = ref(null)

const commentContent = ref('')
const isEditing = ref(false)
const editTitle = ref('')
const editContent = ref('')

// 좋아요 여부 확인 
const isLiked = computed(() => {
  const likeUsers = post.value?.like_users
  const myId = currentUserId.value

  // 데이터가 아직 안 왔으면 false
  if (!likeUsers || !myId) return false

  // 배열 안의 ID와 내 ID를 둘 다 '문자열'로 바꿔서 비교
  return likeUsers.some(id => String(id) === String(myId))
})

// 게시글 상세 데이터 가져오기
const fetchPostDetail = () => {
  axios({
    method: 'get',
    url: `http://127.0.0.1:8000/posts/${route.params.id}/`,
  })
  .then(res => {
    post.value = res.data
    editTitle.value = res.data.title
    editContent.value = res.data.content
  })
  .catch(err => console.error(err))
}

// 현재 로그인한 유저 정보 가져오기
const fetchCurrentUser = () => {
  const token = localStorage.getItem('token')
  if (!token) return
  
  axios({
    method: 'get',
    url: 'http://127.0.0.1:8000/accounts/user/',
    headers: { Authorization: `Token ${token}` }
  })
  .then(res => {
    console.log('유저 정보:', res.data) // 데이터 확인용 로그
    
    // pk가 없으면 id를 찾도록 안전장치 추가
    currentUserId.value = res.data.pk || res.data.id 
    currentUserUsername.value = res.data.username
    currentUserNickname.value = res.data.nickname
  })
  .catch(err => console.error(err))
}

// 게시글 수정 제출
const updatePost = () => {
  const token = localStorage.getItem('token')
  axios({
    method: 'put',
    url: `http://127.0.0.1:8000/posts/${route.params.id}/`,
    headers: { Authorization: `Token ${token}` },
    data: {
      title: editTitle.value,
      content: editContent.value
    }
  })
  .then(res => {
    post.value = res.data
    isEditing.value = false
    alert('도토리 게시글이 수정되었습니다! 🌰')
  })
}

// 게시글 삭제
const deletePost = () => {
  if (confirm('정말 이 글을 삭제하시겠습니까? 😢')) {
    const token = localStorage.getItem('token')
    axios({
      method: 'delete',
      url: `http://127.0.0.1:8000/posts/${route.params.id}/`,
      headers: { Authorization: `Token ${token}` }
    })
    .then(() => {
      alert('삭제되었습니다.')
      router.push({ name: 'PostListView' })
    })
  }
}

// 게시글 좋아요 토글
const toggleLike = () => {
  const token = localStorage.getItem('token')
  if (!token) {
    alert('로그인이 필요한 기능입니다! 🐿️')
    return
  }
  axios({
    method: 'post',
    url: `http://127.0.0.1:8000/posts/${route.params.id}/likes/`,
    headers: { Authorization: `Token ${token}` }
  })
  .then(() => fetchPostDetail())
}

// 댓글 작성
const createComment = () => {
  if (!commentContent.value.trim()) {
    alert('내용을 입력해주세요! 🐿️')
    return
  }
  const token = localStorage.getItem('token')
  axios({
    method: 'post',
    url: `http://127.0.0.1:8000/posts/${route.params.id}/comments/`,
    headers: { Authorization: `Token ${token}` },
    data: { content: commentContent.value }
  })
  .then(() => {
    commentContent.value = ''
    fetchPostDetail()
    alert('댓글 등록 완료! 도토리 2개 적립! 🌰')
  })
}

// 댓글 좋아요 토글
const toggleCommentLike = (commentId) => {
  const token = localStorage.getItem('token')
  axios({
    method: 'post',
    url: `http://127.0.0.1:8000/posts/comments/${commentId}/likes/`,
    headers: { Authorization: `Token ${token}` }
  })
  .then(() => fetchPostDetail())
}

onMounted(() => {
  fetchPostDetail()
  fetchCurrentUser()
})
</script>

<style scoped>
.text-brown { color: #5D4037; }
.bg-apricot { background-color: #FFCCBC; }
.btn-brown { background-color: #8D6E63; }
.btn-brown:hover { background-color: #6D4C41; }

/* 버튼 전환 효과 추가 */
.transition-btn {
  transition: all 0.3s ease;
}
</style>