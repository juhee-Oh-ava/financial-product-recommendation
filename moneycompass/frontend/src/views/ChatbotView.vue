<template>
  <div class="container my-5 font-monospace">
    <div class="row justify-content-center">
      <div class="col-md-8 col-lg-6">

        <div class="card border-0 shadow-lg rounded-4 overflow-hidden" style="height: 600px;">

          <div class="card-header bg-brown text-white p-3 d-flex align-items-center justify-content-between">
            <div class="d-flex align-items-center gap-2">
              <div class="bg-white rounded-circle d-flex align-items-center justify-content-center"
                style="width: 40px; height: 40px;">
                <span class="fs-4">🐿️</span>
              </div>
              <div>
                <h5 class="mb-0 fw-bold">토리 챗봇</h5>
                <small class="opacity-75">무엇이든 물어보세요!</small>
              </div>
            </div>
            <button @click="$router.go(-1)" class="btn btn-sm btn-outline-light border-0 rounded-circle">
              ✖
            </button>
          </div>

          <div class="card-body bg-light overflow-auto p-4" ref="chatContainer">
            <div class="d-flex justify-content-start mb-3">
              <div class="chat-bubble bot-bubble shadow-sm">
                안녕하세요! 금융 비서 토리예요 🌰<br>
                궁금한 금융 상품이나 용어가 있다면 저에게 물어봐 주세요.
              </div>
            </div>

            <div v-for="(msg, index) in messages" :key="index" class="d-flex mb-3"
              :class="msg.isUser ? 'justify-content-end' : 'justify-content-start'">

              <div v-if="!msg.isUser" class="me-2 mt-1">
                <span class="fs-5">🐿️</span>
              </div>

              <div class="chat-bubble shadow-sm" :class="msg.isUser ? 'user-bubble' : 'bot-bubble'">
                <span v-html="formatMessage(msg.text)"></span>
                <div v-if="msg.hasAction" class="mt-3 pt-2 border-top border-light">
                  <button @click="goRecommendPage" class="btn btn-sm btn-brown w-100 rounded-pill fw-bold">
                    맞춤 상품 보러가기 🧭
                  </button>
                </div>
              </div>
            </div>

            <div v-if="isLoading" class="d-flex justify-content-start mb-3">
              <div class="me-2 mt-1"><span class="fs-5">🐿️</span></div>
              <div class="chat-bubble bot-bubble shadow-sm">
                <div class="typing-indicator">
                  <span></span><span></span><span></span>
                </div>
              </div>
            </div>
          </div>

          <div class="card-footer bg-white p-3 border-top">
            <form @submit.prevent="sendMessage" class="d-flex gap-2">
              <input v-model="userInput" type="text" class="form-control rounded-pill bg-light border-0 px-4"
                placeholder="질문을 입력하세요..." :disabled="isLoading">
              <button type="submit"
                class="btn btn-brown rounded-circle d-flex align-items-center justify-content-center shadow-sm"
                style="width: 46px; height: 46px;" :disabled="isLoading || !userInput.trim()">
                ➤
              </button>
            </form>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue' // watch 제거 (사용 안 함)
import axios from 'axios'
// import { useCounterStore } from '@/stores/counter' // 스토어 대신 로컬스토리지 사용 권장
import { useRouter } from 'vue-router'

// const store = useCounterStore() // 제거 가능
const messages = ref([])
const userInput = ref('')
const isLoading = ref(false)
const chatContainer = ref(null)
const router = useRouter()

// 스크롤을 항상 바닥으로 내리는 함수
const scrollToBottom = async () => {
  await nextTick()
  if (chatContainer.value) {
    chatContainer.value.scrollTop = chatContainer.value.scrollHeight
  }
}

// 텍스트 줄바꿈 처리
const formatMessage = (text) => {
  return text.replace(/\n/g, '<br>')
}

const sendMessage = () => {
  const text = userInput.value.trim()
  if (!text) return

  // 1. 사용자 메시지 화면에 추가
  messages.value.push({ text: text, isUser: true })
  userInput.value = ''
  scrollToBottom()

  // 2. 로딩 시작
  isLoading.value = true

  // 토큰을 로컬 스토리지에서 직접 가져옵니다.
  const token = localStorage.getItem('token')

  // 토큰이 없으면 경고 후 로그인 페이지로 이동 (선택 사항)
  /*
  if (!token) {
    alert('로그인이 필요합니다.')
    router.push({ name: 'LogInView' })
    return
  }
  */

  // 3. 백엔드 API 호출
  axios.post('http://127.0.0.1:8000/chatbot/api/',
    { q: text },
    { 
      headers: { 
        // store.token 대신 token 변수 사용
        Authorization: `Token ${token}` 
      } 
    }
  )
    .then(res => {
      let rawAnswer = res.data.answer || "응답이 없습니다." // 방어 코드 추가
      let hasAction = false 

      // 태그 감지 로직
      if (rawAnswer.includes('||REC||')) {
        hasAction = true
        rawAnswer = rawAnswer.replace('||REC||', '') 
      }

      messages.value.push({
        text: rawAnswer,
        isUser: false,
        hasAction: hasAction
      })
    })
    .catch(err => {
      console.error('챗봇 에러:', err)
      // 401 에러 구체적 처리
      if (err.response && err.response.status === 401) {
        messages.value.push({ text: "로그인이 만료되었거나 정보가 없습니다. 다시 로그인해 주세요. 🔒", isUser: false })
      } else {
        messages.value.push({ text: "죄송해요, 오류가 발생했어요. 다시 시도해 주세요. 😢", isUser: false })
      }
    })
    .finally(() => {
      isLoading.value = false
      scrollToBottom()
    })
}

// 맞춤 추천 페이지로 이동하는 함수
const goRecommendPage = () => {
  router.push({ name: 'RecommendView' })
}

// 링크 클릭 핸들러
const handleLinkClick = (event) => {
  // 클릭된 요소가 a 태그인지 확인 (혹은 a 태그 내부의 요소인지)
  const target = event.target.closest('a')
  
  // a 태그이고, href 속성이 있다면
  if (target && target.getAttribute('href')) {
    event.preventDefault() // 1. 브라우저의 기본 이동(새로고침) 막기
    const href = target.getAttribute('href')
    
    // 2. Vue Router로 부드럽게 이동
    router.push(href)
  }
}
</script>

<style scoped>
/* 색상 테마 */
.bg-brown {
  background-color: #5D4037;
  color: white;
}

.btn-brown {
  background-color: #5D4037;
  color: white;
  border: none;
}

.btn-brown:hover {
  background-color: #4E342E;
}

/* 말풍선 공통 스타일 */
.chat-bubble {
  max-width: 75%;
  padding: 12px 18px;
  border-radius: 20px;
  font-size: 0.95rem;
  line-height: 1.5;
  word-wrap: break-word;
}

/* 사용자 말풍선 (오른쪽, 갈색) */
.user-bubble {
  background-color: #5D4037;
  color: white;
  border-top-right-radius: 4px;
  /* 말꼬리 효과 */
}

/* 봇 말풍선 (왼쪽, 흰색/회색) */
.bot-bubble {
  background-color: white;
  color: #333;
  border: 1px solid #eee;
  border-top-left-radius: 4px;
}

/* 타이핑 인디케이터 애니메이션 */
.typing-indicator span {
  display: inline-block;
  width: 6px;
  height: 6px;
  background-color: #aaa;
  border-radius: 50%;
  margin: 0 2px;
  animation: typing 1s infinite;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {

  0%,
  100% {
    transform: translateY(0);
  }

  50% {
    transform: translateY(-4px);
  }
}

/* 스크롤바 커스텀 */
::-webkit-scrollbar {
  width: 6px;
}

::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 10px;
}
</style>