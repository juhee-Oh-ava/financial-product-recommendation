const app = new Vue({
    el: '#app', // base.html의 id="app" 영역을 제어
    delimiters: ['[[', ']]'], // Django 문법 충돌 방지
    data: {
        loading: true, // 로딩 상태 관리
        products: []   // 상품 데이터 담을 곳
    },
    methods: {
        fetchProducts: function() {
            // 기존에 사용하시던 API 주소 그대로 사용
            axios.get('/finances/api/products/')
                .then(response => {
                    console.log('데이터 로드 성공:', response.data);
                    this.products = response.data; // 데이터 저장 -> 화면 자동 갱신
                    this.loading = false;          // 로딩 끝
                })
                .catch(error => {
                    console.error('상품 로드 중 에러 발생:', error);
                    this.loading = false; // 에러나도 로딩은 꺼야 함
                });
        }
    },
    mounted: function() {
        // 페이지 로드 시 자동 실행
        this.fetchProducts();
    }
});