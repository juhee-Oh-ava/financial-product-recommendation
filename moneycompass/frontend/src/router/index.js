import { createRouter, createWebHistory } from 'vue-router'
import ProductsView from '@/views/ProductsView.vue'
import ProductDetailView from '@/views/ProductDetailView.vue'
import HomeView from '@/views/HomeView.vue'
import LoginView from '@/views/LoginView.vue'
import SignUpView from '@/views/SignUpView.vue'
import MyPageView from '@/views/MyPageView.vue'
import AdminView from '@/views/AdminView.vue'
import { useCounterStore } from '@/stores/counter'
import ExchangeView from '@/views/ExchangeView.vue'
import BankMapView from '@/views/BankMapView.vue'
import PostListView from '@/views/PostListView.vue'
import PostDetailView from '@/views/PostDetailView.vue'
import PostCreateView from '@/views/PostCreateView.vue'
import RecommendView from '@/views/RecommendView.vue'
import StockVideoView from '@/views/StockVideoView.vue'
import VideoDetailView from '@/views/VideoDetailView.vue'
import StockNewsListView from '@/views/StockNewsListView.vue'
import CommodityView from '@/views/CommodityView.vue'
import ChatbotView from '@/views/ChatbotView.vue'
import JoinedProductsView from '@/views/JoinedProductsView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/admin',
      name: 'AdminView',
      component: AdminView,
      // 관리자가 아니면 홈으로 튕겨내는 가드
      beforeEnter: (to, from, next) => {
        const store = useCounterStore()
        if (localStorage.getItem('isSuperuser') === 'true') {
          next()
        } else {
          alert('관리자 권한이 필요합니다.')
          next({ name: 'home' })
        }
      }
    },
    {
      path: '/',
      name: 'home',
      component: HomeView
    },
    {
      path: '/products',
      name: 'products',
      component: ProductsView
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView
    },
    {
      path: '/signup',
      name: 'signup',
      component: SignUpView
    },
    {
      path: '/mypage',
      name: 'mypage',
      component: MyPageView
    },
    {
      path: '/product/:type/:productId',
      name: 'product-detail',
      component: ProductDetailView
    },
    {
      path: '/exchange',
      name: 'exchange',
      component: ExchangeView
    },
    {
      path: '/exchange/commodities',
      name: 'CommodityView',
      component: CommodityView
    },
    {
      path: '/bank-map',
      name: 'bank-map',
      component: BankMapView
    },
    {
      path: '/posts',
      name: 'PostListView',
      component: PostListView
    },
    {
      path: '/posts/:id',
      name: 'PostDetailView',
      component: PostDetailView
    },
    {
      path: '/posts/create',
      name: 'PostCreateView',
      component: PostCreateView
    },
    {
      path: '/recommend',
      name: 'RecommendView',
      component: RecommendView
    },
    {
      path: '/stock-video',
      name: 'StockVideoView',
      component: StockVideoView
    },
    {
      path: '/video/:videoId', // 동적 파라미터 :videoId
      name: 'VideoDetailView',
      component: VideoDetailView
    },
    {
      path: '/stock-news',
      name: 'StockNewsListView',
      component: StockNewsListView
    },
    {
      path: '/chatbot',
      name: 'chatbot',
      component: ChatbotView
    },
    {
      path: '/joined-products',
      name: 'JoinedProductsView',
      component: JoinedProductsView,
      meta: { requiresAuth: true } // 로그인 필요
    },
  ],
})

export default router
