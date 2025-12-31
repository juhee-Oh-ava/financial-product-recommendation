document.addEventListener('DOMContentLoaded', function() {
  axios.get('/stocks/stock_news/')
  .then(function(response) {
    const newsList = response.data;
    const newsListContainer = document.querySelector('#news-list')

    // 기존 내용 비우기 (중복 로드 방지)
      newsListContainer.innerHTML = '';

    newsList.forEach(news => {
                const newsItem = document.createElement('div')

                newsItem.classList.add('news-item', 'card-body', 'col', 'mb-4', 'border', 'rounded')
                newsItem.style.cursor = 'pointer'

                // 뉴스 제목
                const newsTitleHTag = document.createElement('h5')
                const newsTitleATag= document.createElement('a')
                newsTitleATag.href = news.link
                newsTitleATag.target = '_blank'
                newsTitleATag.style.textDecoration = 'none'
                newsTitleATag.innerHTML = news.title
                newsTitleHTag.appendChild(newsTitleATag)

                // 뉴스 내용
                const newsDescription = document.createElement('p')
                newsDescription.classList.add('mb-1')
                newsDescription.innerHTML = news.description

                // 뉴스 날짜
                const newsDatePTag = document.createElement('p')
                const newsDateSmallTag = document.createElement('small')
                newsDateSmallTag.classList.add('text-muted');
                newsDateSmallTag.innerHTML = news.pub_date
                newsDatePTag.appendChild(newsDateSmallTag)

                newsItem.appendChild(newsTitleHTag)
                newsItem.appendChild(newsDescription)
                newsItem.appendChild(newsDatePTag)
                newsListContainer.appendChild(newsItem)

                // 뉴스 click 하면 상세 보기
                newsItem.addEventListener('click', () => newsView(news.id));

                newsItem.addEventListener('mouseenter', (e) => { e.currentTarget.classList.add('bg-secondary-subtle') })
                newsItem.addEventListener('mouseleave', (e) => { e.currentTarget.classList.remove('bg-secondary-subtle') })
    })
  })
  .catch(function(error) {
    console.error('뉴스를 불러오는 중 오류 발생:', error);
  })
})

// 상세 보기 함수
function newsView(id) {
  axios.get(`/stocks/${id}/`)
    .then(res => {
      const newsDetail = document.querySelector("#news-detail");
      if (!newsDetail) return;

      newsDetail.querySelector('.detail-title').innerHTML = res.data.title;
      newsDetail.querySelector('.detail-description').innerHTML = res.data.description;
      newsDetail.querySelector('.detail-date').innerHTML = res.data.pub_date;

      newsDetail.classList.remove('d-none');
      // 상세 내용으로 스크롤 이동 기능 추가 가능
      newsDetail.scrollIntoView({ behavior: 'smooth' });
    })
    .catch(err => {
      console.error("뉴스 상세 조회 실패", err);
    });
}