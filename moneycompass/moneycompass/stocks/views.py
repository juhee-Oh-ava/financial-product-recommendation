from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.shortcuts import render
from datetime import datetime
import requests
import pytz

from django.conf import settings
from .models import News

# Create your views here.
def index(request):
    return render(request, 'stocks/index.html')

@api_view(['GET'])
def stock_news(request):
    client_id = settings.NAVER_CLIENT_ID
    client_secret = settings.NAVER_CLIENT_SECRET
    url = settings.NAVER_SEARCH_URL

    # 🐿️ 쿼리 파라미터로 검색어(기본값: 주식)와 개수 조절 가능하도록 설정
    query = request.query_params.get('q', '주식')
    display_count = request.query_params.get('count', 10)

    params = {
        "query" : query,    # 검색어
        "display" : display_count,    # 한 번에 표시할 검색 결과 개수
        "start" : 1,        # 검색 시작 위치
        "sort" : "sim",     # 정렬 방법
    }
    headers = {
        "X-Naver-Client-Id": client_id,
        "X-Naver-Client-Secret": client_secret
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        # 401(인증오류)이나 404가 뜨는지 확인하기 위해 추가
        if response.status_code != 200:
            return Response({"error": f"API 호출 실패: {response.status_code}"}, status=response.status_code)
            
        data = response.json()
        news_list = []

        for item in data.get('items', []):
            news_list.append({
                "title": item.get('title'),
                "link": item.get('link'),
                "description": item.get('description'),
                "pub_date": item.get('pubDate'), # 가공 없이 전달
            })
        return Response(news_list)
        
    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def detail_news(request, pk):
    news = get_object_or_404(News, pk=pk)

    data = {
        "id": news.id,
        "title": news.title,
        "description": news.description,
        "pub_date": news.pub_date.strftime("%Y-%m-%d %H:%M:%S"),
        "link": news.link,
    }
    return Response(data)

@api_view(['GET'])
def youtube_search(request):
    query = request.query_params.get('q') # Vue에서 보낼 검색어
    if not query:
        return Response({"message": "검색어를 입력하세요."}, status=400)

    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        'key': settings.YOUTUBE_API_KEY,
        'part': 'snippet',
        'q': f"{query} 주식 분석", # 검색 정확도를 위해 '주식 분석' 키워드 추가
        'type': 'video',
        'maxResults': 9, # 카드 렌더링용 9개
        'regionCode': 'KR',
    }
    
    response = requests.get(url, params=params)
    return Response(response.json())

@api_view(['GET'])
def youtube_video_detail(request):
    video_id = request.query_params.get('videoId')
    api_key = settings.YOUTUBE_API_KEY
    # 검색(search)이 아니라 영상 상세(videos) 엔드포인트를 써야 정보가 정확합니다.
    url = "https://www.googleapis.com/youtube/v3/videos"
    
    params = {
        'key': api_key,
        'part': 'snippet',
        'id': video_id,
    }
    
    response = requests.get(url, params=params)
    return Response(response.json())