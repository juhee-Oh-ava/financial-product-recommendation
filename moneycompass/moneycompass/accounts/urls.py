from django.urls import path, include
from . import views

app_name = 'accounts'

urlpatterns = [
    # 1. 로그인, 로그아웃, 비밀번호 변경, 회원정보 수정(user)
    # 이 한 줄이 login/, logout/, password/change/, user/ 등을 모두 생성합니다.
    path('', include('dj_rest_auth.urls')),

    # 2. 회원가입
    path('signup/', include('dj_rest_auth.registration.urls')),
    
    # 3. 회원탈퇴 (라이브러리에 없으므로 일단 유지하거나 나중에 APIView로 변경 필요)
    path('withdrawal/', views.user_withdrawal),
]
