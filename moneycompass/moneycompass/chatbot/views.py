from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .services import ask_gms

# Vue에서 바로 호출할 API만 남깁니다.
@api_view(['POST'])
# @permission_classes([IsAuthenticated]) # 로그인한 사람만 쓰게 하려면 주석 해제
def chatbot_api(request):
    """프론트에서 질문을 받아 GMS 모델 응답 반환"""
    user_text = request.data.get("q", "")
    
    if not user_text:
        return Response({"error": "질문 내용이 없습니다."}, status=status.HTTP_400_BAD_REQUEST)

    answer = ask_gms(user_text)
    return Response({"answer": answer})