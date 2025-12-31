<template>
  <div class="container my-5 font-monospace">
    <div class="row g-4">

      <div class="col-lg-3">
        <div class="card border-0 shadow-sm text-center p-4 h-100">
          <div class="profile-img-container mb-3">
            <div class="fs-3 basic-profile"><ToriMascot size="60px" /></div>
          </div>
          <h5 class="fw-bold">{{ userInfo.username }}</h5>
          <button class="btn btn-sm btn-outline-secondary rounded-pill mt-2">이미지 변경</button>

          <div class="mt-4 text-start">
            <h6 class="fw-bold text-brown">📢 활동 등급</h6>
            <p class="small text-muted">성실한 도토리 수집가</p>
          </div>
        </div>
      </div>

      <div class="col-lg-6">

        <div class="card border-0 shadow-sm p-4 mb-4">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <h4 class="fw-bold mb-0 text-brown">내 정보 관리</h4>
            <button @click="toggleEdit" class="btn btn-sm btn-brown text-white rounded-pill px-3">
              {{ isEditing ? '취소' : '수정하기' }}
            </button>
          </div>
          <div class="user-info-grid">
            <div class="info-item">
              <strong>이름</strong>
              <input v-if="isEditing" v-model="userInfo.nickname" class="form-control form-control-sm w-50">
              <span v-else>{{ userInfo.nickname || '미입력' }}</span>
            </div>
            <div class="info-item">
              <strong>성별</strong>
              <select v-if="isEditing" v-model="userInfo.user_gender" class="form-select form-select-sm w-50">
                <option value="male">남</option>
                <option value="female">여</option>
              </select>
              <span v-else>{{ userInfo.user_gender === 'male' ? '남' : (userInfo.user_gender === 'female' ? '여' : '미설정')
              }}</span>
            </div>
            <div class="info-item"><strong>이메일</strong> <span>{{ userInfo.email }}</span></div>
            <div class="info-item">
              <strong>연락처</strong>
              <input v-if="isEditing" v-model="userInfo.phone" class="form-control form-control-sm w-50"
                placeholder="010-0000-0000">
              <span v-else>{{ userInfo.phone || '미입력' }}</span>
            </div>
            <div class="info-item">
              <strong>나이</strong>
              <input v-if="isEditing" type="number" v-model="userInfo.age" class="form-control form-control-sm w-50">
              <span v-else>{{ userInfo.age || '-' }}세</span>
            </div>
            <div class="info-item">
              <strong>투자성향</strong>
              <select v-if="isEditing" v-model="userInfo.personality" class="form-select form-select-sm w-50">
                <option value="보수적">보수적</option>
                <option value="안정적">안정적</option>
                <option value="공격적">공격적</option>
              </select>
              <span v-else class="badge bg-apricot text-dark">{{ userInfo.personality || '분석 전' }}</span>
            </div>
            <div class="info-item">
              <strong>주거래은행</strong>
              <select v-if="isEditing" v-model="userInfo.main_bank" class="form-select form-select-sm w-50">
                <option value="" disabled>은행을 선택하세요</option>
                <option v-for="bank in bankList" :key="bank" :value="bank">{{ bank }}</option>
              </select>
              <span v-else>{{ userInfo.main_bank || '미입력' }}</span>
            </div>
            <div class="info-item">
              <strong>연봉정보</strong>
              <select v-if="isEditing" v-model="userInfo.salary_range" class="form-select form-select-sm w-50">
                <option value="2000만 원 이하">2000만 원 이하</option>
                <option value="2000 ~ 4000만 원">2000 ~ 4000만 원</option>
                <option value="4000 ~ 6000만 원">4000 ~ 6000만 원</option>
                <option value="6000 ~ 8000만 원">6000 ~ 8000만 원</option>
                <option value="1억 원 이상">1억 원 이상</option>
              </select>
              <span v-else>{{ userInfo.salary_range || '미입력' }}</span>
            </div>
            <div v-if="isEditing" class="text-end mt-3">
              <button @click="updateProfile" class="btn btn-success btn-sm rounded-pill px-4 shadow-sm">저장하기 🌰</button>
            </div>
          </div>
        </div>

        <div class="card border-0 shadow-sm p-4 mb-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold text-success mb-0">💰 나의 금융 보관함</h5>
            <ul class="nav nav-pills custom-pills">
              <li class="nav-item">
                <button class="nav-link btn-sm py-1 px-3" :class="{ active: financeTab === 'likes' }"
                  @click="financeTab = 'likes'">
                  관심상품 ⭐
                </button>
              </li>
              <li class="nav-item ms-1">
                <button class="nav-link btn-sm py-1 px-3" :class="{ active: financeTab === 'joined' }"
                  @click="financeTab = 'joined'">
                  가입상품 📝
                </button>
              </li>
            </ul>
          </div>

          <div class="tab-content">
            <div v-if="financeTab === 'likes'">
              <div v-if="likedProducts.length > 0">
                <div v-for="product in likedProducts" :key="product.id" @click="goProductDetail(product)"
                  class="product-item p-3 border rounded-4 mb-2 d-flex justify-content-between align-items-center bg-white shadow-sm-hover">
                  <div class="d-flex align-items-center gap-3">
                    <span v-if="product.type === 'deposit'"
                      class="badge bg-primary bg-opacity-10 text-primary rounded-pill">예금</span>
                    <span v-else-if="product.type === 'saving'"
                      class="badge bg-success bg-opacity-10 text-success rounded-pill">적금</span>
                    <span v-else class="badge bg-warning bg-opacity-10 text-warning rounded-pill">연금</span>
                    <div>
                      <div class="small text-muted">{{ product.kor_co_nm }}</div>
                      <span class="fw-bold text-dark">{{ product.fin_prdt_nm }}</span>
                    </div>
                  </div>
                  <i class="bi bi-chevron-right text-muted"></i>
                </div>
              </div>

              <div v-else class="empty-state-box text-center py-5">
                <div class="fs-3 mb-2">⭐</div>
                <p class="text-muted mb-3">아직 찜한 금융 상품이 없어요.</p>
                <RouterLink :to="{ name: 'RecommendView' }" class="btn btn-cta-green rounded-pill px-4 shadow-sm">
                  나에게 맞는 상품 찾기 🧭
                </RouterLink>
              </div>
            </div>

            <div v-if="financeTab === 'joined'">
              <div v-if="joinedProducts.length > 0">
                
                <div class="mb-3 p-3 bg-acorn-light rounded-4 d-flex justify-content-between align-items-center border border-warning border-opacity-25">
                  <div class="text-start">
                    <h6 class="fw-bold text-brown mb-1">📊 내 자산 포트폴리오 분석</h6>
                    <span class="small text-muted">금리 비교 차트와 상세 관리가 필요하신가요?</span>
                  </div>
                  <RouterLink :to="{ name: 'JoinedProductsView' }" class="btn btn-brown btn-sm rounded-pill px-3 shadow-sm">
                    자세히 보기 >
                  </RouterLink>
                </div>
                <div v-for="product in joinedProducts" :key="product.id" @click="goProductDetail(product)"
                  class="product-item p-3 border rounded-4 mb-2 d-flex justify-content-between align-items-center bg-white shadow-sm-hover">
                  <div class="d-flex align-items-center gap-3">
                    <span class="badge bg-secondary rounded-pill">가입완료</span>
                    <div>
                      <div class="small text-muted">{{ product.kor_co_nm }}</div>
                      <span class="fw-bold text-dark">{{ product.fin_prdt_nm }}</span>
                    </div>
                  </div>
                  <i class="bi bi-chevron-right text-muted"></i>
                </div>
              </div>

              <div v-else class="empty-state-box text-center py-5">
                <div class="fs-3 mb-2">📝</div>
                <p class="text-muted mb-3">가입 내역이 텅 비었어요.</p>
                <RouterLink :to="{ name: 'RecommendView' }" class="btn btn-cta-blue rounded-pill px-4 shadow-sm">
                  인기 상품 추천받기 🚀
                </RouterLink>
              </div>
            </div>
          </div>
        </div>

        <div class="card border-0 shadow-sm p-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold text-brown mb-0">📢 커뮤니티 활동</h5>
            <ul class="nav nav-pills custom-pills">
              <li class="nav-item">
                <button class="nav-link btn-sm py-1 px-3" :class="{ active: communityTab === 'posts' }"
                  @click="communityTab = 'posts'">
                  작성글 ✍️
                </button>
              </li>
              <li class="nav-item ms-1">
                <button class="nav-link btn-sm py-1 px-3" :class="{ active: communityTab === 'likes' }"
                  @click="communityTab = 'likes'">
                  좋아요 ❤️
                </button>
              </li>
            </ul>
          </div>

          <div class="tab-content">
            <div v-if="communityTab === 'posts'">
              <div v-if="userInfo.my_posts && userInfo.my_posts.length > 0">
                <div v-for="post in userInfo.my_posts" :key="post.id" @click="goPostDetail(post.id)"
                  class="post-item py-2 border-bottom d-flex justify-content-between align-items-center hover-text-brown cursor-pointer">
                  <div class="text-truncate">
                    <span class="fw-bold">{{ post.title }}</span>
                    <span class="text-muted small ms-2">{{ new Date(post.created_at).toLocaleDateString() }}</span>
                  </div>
                  <span class="badge bg-light text-dark border">❤️ {{ post.like_count }}</span>
                </div>
              </div>
              <div v-else class="text-center py-5">
                <p class="text-muted small mb-0">아직 작성한 글이 없어요. 🐿️</p>
              </div>
            </div>

            <div v-if="communityTab === 'likes'">
              <div v-if="userInfo.liked_posts && userInfo.liked_posts.length > 0">
                <div v-for="post in userInfo.liked_posts" :key="post.id" @click="goPostDetail(post.id)"
                  class="post-item py-2 border-bottom d-flex justify-content-between align-items-center hover-text-brown cursor-pointer">
                  <div class="text-truncate">
                    <span class="fw-bold">{{ post.title }}</span>
                    <span class="text-muted small ms-2">작성일: {{ new Date(post.created_at).toLocaleDateString() }}</span>
                  </div>
                  <i class="bi bi-heart-fill text-danger"></i>
                </div>
              </div>
              <div v-else class="text-center py-5">
                <p class="text-muted small mb-0">좋아요 누른 글이 없어요. 🌰</p>
              </div>
            </div>
          </div>
        </div>

      </div>

      <div class="col-lg-3">
        <div class="card border-0 shadow-sm p-4 bg-acorn-light text-center h-100">
          <h5 class="fw-bold text-brown mb-3">내 도토리 지갑</h5>
          <div class="acorn-count-box">
            <span class="acorn-icon">🌰</span>
            <span class="count-num">{{ userInfo.acorns || 0 }}</span>
          </div>
          <p class="small text-muted mt-3">글 작성 +10 | 댓글 +2 <br> 꾸준히 모아 부자 되세요!</p>
          <hr>
          <div class="d-grid">
            <button class="btn btn-outline-brown btn-sm">도토리 획득 내역</button>
          </div>
        </div>
      </div>
    </div>

    <div class="row mt-5">
      <div class="col-12 text-center">
        <hr class="w-25 mx-auto mb-4" style="opacity: 0.1;">
        <button @click="handleWithdrawal"
          class="btn btn-sm btn-link text-danger text-decoration-none opacity-50 hover-opacity-100">
          회원 탈퇴하기
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useCounterStore } from '@/stores/counter'
import { useRouter } from 'vue-router'
import ToriMascot from '@/components/ToriMascot.vue'

const store = useCounterStore()
const router = useRouter()

const isEditing = ref(false)
const financeTab = ref('likes')
const communityTab = ref('posts')

const likedProducts = ref([])
const joinedProducts = ref([])

const userInfo = ref({
  username: '', email: '', nickname: '', phone: '', age: null,
  user_gender: '', personality: '', main_bank: '', salary_range: '',
  acorns: 0, my_posts: [], liked_posts: []
})

const bankList = [
  '우리은행', '국민은행', '신한은행', '하나은행', '농협은행',
  'IBK기업은행', '카카오뱅크', '토스뱅크', '케이뱅크', '새마을금고',
  '수협은행', '신협', '우체국'
]

const fetchMyData = () => {
  const token = localStorage.getItem('token')
  axios.get('http://127.0.0.1:8000/accounts/user/', { headers: { Authorization: `Token ${token}` } })
    .then(res => userInfo.value = res.data)
    .catch(err => console.error(err))
}

const fetchLikedProducts = () => {
  const token = localStorage.getItem('token')
  axios.get('http://127.0.0.1:8000/finances/my-likes/', { headers: { Authorization: `Token ${token}` } })
    .then(res => likedProducts.value = res.data)
    .catch(err => console.error(err))
}

const fetchJoinedProducts = () => {
  const token = localStorage.getItem('token')
  axios.get('http://127.0.0.1:8000/finances/my-joined/', { headers: { Authorization: `Token ${token}` } })
    .then(res => joinedProducts.value = res.data)
    .catch(err => console.error(err))
}

const updateProfile = () => {
  const token = localStorage.getItem('token')
  axios.put('http://127.0.0.1:8000/accounts/user/', userInfo.value, { headers: { Authorization: `Token ${token}` } })
    .then(res => {
      alert('정보가 수정되었습니다! 🐿️')
      userInfo.value = res.data
      isEditing.value = false
    })
    .catch(err => alert('저장 실패! 입력값을 확인해주세요.'))
}

const toggleEdit = () => { isEditing.value = !isEditing.value }

const goPostDetail = (id) => {
  router.push({ name: 'PostDetailView', params: { id: id } })
}

const goProductDetail = (product) => {
  router.push({ name: 'product-detail', params: { type: product.type, productId: product.id } })
}

const handleWithdrawal = () => {
  if (confirm('정말 떠나시겠습니까? 🐿️')) {
    const token = localStorage.getItem('token')
    axios.delete('http://127.0.0.1:8000/accounts/withdrawal/', { headers: { Authorization: `Token ${token}` } })
      .then(() => {
        localStorage.removeItem('token')
        store.token = null
        router.push({ name: 'home' })
      })
  }
}

onMounted(() => {
  fetchMyData()
  fetchLikedProducts()
  fetchJoinedProducts()
})
</script>

<style scoped>
/* 색상 테마 */
.text-brown {
  color: #5D4037;
}

.bg-apricot {
  background-color: #FFCCBC;
}

.bg-acorn-light {
  background-color: #EFEBE9;
}

.btn-brown {
  background-color: #8D6E63;
  border: none;
}

.btn-brown:hover {
  background-color: #6D4C41;
}

.btn-outline-brown {
  color: #8D6E63;
  border-color: #8D6E63;
}

.btn-outline-brown:hover {
  background-color: #8D6E63;
  color: white;
}

/* 프로필 이미지 */
.basic-profile {
  font-size: 5rem;
  background: #fdfdfd;
  border-radius: 50%;
  width: 120px;
  height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  border: 4px solid #FFCCBC;
}

/* 유저 정보 그리드 */
.user-info-grid .info-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #f8f9fa;
  font-size: 0.95rem;
}

/* 도토리 지갑 */
.acorn-count-box {
  background: white;
  padding: 20px;
  border-radius: 15px;
  box-shadow: inset 0 0 5px rgba(0, 0, 0, 0.05);
}

.count-num {
  font-size: 2.5rem;
  font-weight: bold;
  color: #5D4037;
}

.acorn-icon {
  font-size: 2rem;
  margin-right: 10px;
}

/* 탭 버튼 스타일 */
.custom-pills .nav-link {
  color: #8D6E63;
  background-color: #fff;
  border: 1px solid #eee;
  border-radius: 50px;
  font-size: 0.85rem;
  font-weight: bold;
  transition: all 0.2s;
}

.custom-pills .nav-link.active {
  background-color: #5D4037;
  color: white !important;
  box-shadow: 0 4px 10px rgba(93, 64, 55, 0.3);
  border-color: #5D4037;
}

/* 빈 화면 꾸미기 스타일 */
.empty-state-box {
  background-color: #fafafa;
  border: 2px dashed #e0e0e0;
  border-radius: 16px;
}

/* 추천받으러 가기 버튼 (초록색) */
.btn-cta-green {
  background-color: #4CAF50;
  color: white;
  border: none;
  transition: transform 0.2s;
}

.btn-cta-green:hover {
  background-color: #388E3C;
  transform: translateY(-2px);
  color: white;
}

/* 추천받으러 가기 버튼 (파란색) */
.btn-cta-blue {
  background-color: #2196F3;
  color: white;
  border: none;
  transition: transform 0.2s;
}

.btn-cta-blue:hover {
  background-color: #1976D2;
  transform: translateY(-2px);
  color: white;
}

/* 리스트 아이템 인터랙션 */
.product-item {
  transition: transform 0.2s, box-shadow 0.2s;
  cursor: pointer;
}

.shadow-sm-hover:hover {
  transform: translateY(-3px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08) !important;
  border-color: #d7ccc8 !important;
}

.hover-text-brown:hover .fw-bold {
  color: #5D4037;
}

.cursor-pointer {
  cursor: pointer;
}
</style>