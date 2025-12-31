# exchange/views.py
import os
import pandas as pd
import requests
from django.conf import settings
from rest_framework.response import Response
from rest_framework.decorators import api_view
from datetime import datetime

@api_view(['GET'])
def get_exchange_rates(request):
    # 1. 한국수출입은행 API 설정
    auth_key = settings.EXIM_API_KEY # .env에 설정된 키
    searchdate = datetime.now().strftime('%Y%m%d') # 오늘 날짜 (YYYYMMDD)
    
    # 11시 이전이거나 주말이면 데이터가 없을 수 있으므로, 
    # 실제 서비스에선 DB에 저장된 '가장 최근 데이터'를 불러오는 로직이 필요하지만
    # 일단 API 호출 로직부터 구현합니다.
    url = f"https://oapi.koreaexim.go.kr/site/program/financial/exchangeJSON?authkey={auth_key}&searchdate={searchdate}&data=AP01"

    try:
        response = requests.get(url, verify=False) # SSL 인증서 문제 무시 (개발환경용)
        data = response.json()
        
        # 2. 데이터 가공
        rates = {}
        if data:
            for item in data:
                cur_unit = item['cur_unit']
                deal_bas_r = item['deal_bas_r'].replace(',', '') # 쉼표 제거 "1,300" -> "1300"

                if cur_unit == 'USD':
                    rates['USD'] = float(deal_bas_r)
                elif cur_unit == 'EUR':
                    rates['EUR'] = float(deal_bas_r)
                elif cur_unit == 'CNY':
                    rates['CNY'] = float(deal_bas_r)
                elif cur_unit == 'JPY(100)':
                    # JPY는 100엔 단위로 오므로 1엔 단위로 변환해서 저장
                    rates['JPY'] = float(deal_bas_r) / 100
            
            return Response(rates)
        
        else:
            # 주말/공휴일이라 데이터가 없는 경우 (임시 더미 데이터 전송)
            # 나중에는 DB에서 어제 데이터를 꺼내오는 방식으로 바꿔야 합니다.
            print("⚠️ API 데이터 없음 (휴일이거나 영업시간 전)")
            return Response({
                'USD': 1320.0, 'EUR': 1450.0, 'JPY': 9.2, 'CNY': 185.0
            })

    except Exception as e:
        print(f"에러 발생: {e}")
        return Response({'error': str(e)}, status=500)

@api_view(['GET'])
def commodity_list(request):
    # 1. 어떤 자산인지, 기간은 언제인지 받기
    commodity_type = request.GET.get('type', 'gold') # 기본값 gold
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    # 2. 파일 경로 (backend/data 폴더 안에 있어야 함)
    file_name = f"{commodity_type.capitalize()}_prices.xlsx"
    file_path = os.path.join(settings.BASE_DIR, 'data', file_name)

    try:
        # 3. 엑셀 읽기
        df = pd.read_excel(file_path)
        df.columns = df.columns.str.strip() # 컬럼명 앞뒤 공백 제거
        
        # 4. 데이터 전처리 (중요!)
        # 날짜 변환
        df['Date'] = pd.to_datetime(df['Date'])
        
        # 가격 데이터 정리 ('Close/Last' 컬럼 사용)
        # 혹시 '$2,000' 처럼 문자열일 경우를 대비해 숫자만 남기고 변환
        if df['Close/Last'].dtype == 'object':
            df['Close/Last'] = df['Close/Last'].astype(str).str.replace('$', '').str.replace(',', '')
        df['Close/Last'] = pd.to_numeric(df['Close/Last'])

        # 5. 기간 필터링
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]

        # 6. 날짜 오름차순 정렬 (과거 -> 현재)
        df = df.sort_values('Date')

        # 7. JSON 변환
        data = []
        for index, row in df.iterrows():
            data.append({
                'date': row['Date'].strftime('%Y-%m-%d'),
                'price': row['Close/Last'] # 👈 확인해주신 컬럼명 적용
            })
            
        return Response(data)

    except FileNotFoundError:
        print(f"파일 없음: {file_path}") # 디버깅용 로그
        return Response({'error': '데이터 파일을 찾을 수 없습니다.'}, status=404)
    except Exception as e:
        print(f"에러 발생: {e}") # 디버깅용 로그
        return Response({'error': str(e)}, status=500)