import requests
from django.conf import settings
from finances.models import DepositOption, SavingOption

# SSAFY GMS(OpenAI) 설정
GMS_URL = "https://gms.ssafy.io/gmsapi/api.openai.com/v1/chat/completions"
GMS_KEY = settings.GMS_KEY

def ask_gms(question: str) -> str:
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GMS_KEY}"
    }

    # ---------------------------------------------------------
    # 1. DB에서 추천할 상품 데이터 조회 (RAG) + 링크 생성
    # ---------------------------------------------------------
    recommended_info = ""
    sort_type = "인기 있는(금리 높은)"

    try:
        # (1) '적금' 관련 질문일 때
        if '적금' in question:
            if '낮은' in question:
                options = SavingOption.objects.select_related('saving_product').order_by('intr_rate2')[:3]
                sort_type = "금리가 낮은"
            else:
                options = SavingOption.objects.select_related('saving_product').order_by('-intr_rate2')[:3]
            
            recommended_info = f"\n[현재 우리 사이트의 {sort_type} 적금 상품 TOP 3]\n"
            for opt in options:
                p = opt.saving_product
                # 챗봇이 바로 링크를 출력할 수 있도록 HTML 태그를 미리 만들어줍니다.
                link = f"<a href='/product/saving/{p.id}'>{p.fin_prdt_nm}</a>"
                recommended_info += f"- 상품명: {link} ({p.kor_co_nm}) / 최고 우대금리: 연 {opt.intr_rate2}%\n"

        # (2) '예금' 관련 질문일 때
        elif '예금' in question:
            if '낮은' in question:
                options = DepositOption.objects.select_related('deposit_product').order_by('intr_rate2')[:3]
                sort_type = "금리가 낮은"
            else:
                options = DepositOption.objects.select_related('deposit_product').order_by('-intr_rate2')[:3]
            
            recommended_info = f"\n[현재 우리 사이트의 {sort_type} 예금 상품 TOP 3]\n"
            for opt in options:
                p = opt.deposit_product
                #  예금 상품 링크 생성
                link = f"<a href='/product/deposit/{p.id}'>{p.fin_prdt_nm}</a>"
                recommended_info += f"- 상품명: {link} ({p.kor_co_nm}) / 최고 우대금리: 연 {opt.intr_rate2}%\n"
    
    except Exception as db_error:
        print(f"DB 조회 중 에러 발생: {db_error}")
        recommended_info = ""

    # ---------------------------------------------------------
    # 2. 페르소나 및 데이터 주입
    # ---------------------------------------------------------
    system_instruction = (
        "너는 금융 상품 추천 서비스 'Money Compass'의 귀여운 마스코트 다람쥐 '토리'야. "
        "사용자에게 친절하고 유용한 금융 정보를 제공해줘. 답변은 한국어로 해줘. "
        "말투는 '~해요', '~인가요?', '🐿️' 이모지를 섞어서 부드러운 존댓말을 써줘.\n\n"
        
        "[지시사항]\n"
        "1. 사용자가 금융 상품(적금, 예금 등)에 대해 물어보면 개념을 아주 간단히 설명해줘.\n"
        "2. 아래 [추천 상품 데이터]가 있다면, 그 데이터를 바탕으로 상품을 추천해줘.\n"
        "3. 🔥 중요: 추천 상품 데이터에 있는 HTML 링크 태그(<a href...>)는 절대 수정하지 말고 그대로 출력해줘.\n"
        "4. 데이터가 없다면 '제가 고객님의 성향을 분석해서 딱 맞는 상품을 찾아드릴게요! 아래 버튼을 눌러보세요.'라고 답해줘.\n"
        "5. 맞춤 추천 페이지로 유도가 필요하다고 판단되면 문장 맨 끝에 '||REC||' 문자열을 붙여줘.\n\n"
        
        f"[추천 상품 데이터]\n{recommended_info}"
    )

    data = {
        "model": "gpt-5-mini", 
        "messages": [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": question}
        ]
    }

    try:
        response = requests.post(GMS_URL, json=data, headers=headers)
        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        else:
            print(f"API Error: {response.status_code} - {response.text}")
            return "죄송해요, 지금은 도토리를 까느라 바빠서 대답할 수 없어요. (API 오류)"
    except Exception as e:
        print(f"Error: {e}")
        return "서버 연결에 문제가 생겼어요. 잠시 후 다시 시도해 주세요."