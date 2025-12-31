from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def user_withdrawal(request):
    user = request.user
    user.delete()  # 유저 객체 삭제 (연관된 게시글/댓글은 설정에 따라 처리됨)
    return Response({"message": "회원 탈퇴가 완료되었습니다. 그동안 함께해서 즐거웠어요! 🐿️"}, status=status.HTTP_204_NO_CONTENT)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm


class LoginView(APIView):
    def get(self, request):
        # 만약 이미 로그인된 사용자라면, 그 정보를 반환
        if request.user.is_authenticated:
            return Response({"message": "You are already logged in", "username": request.user.username}, status=status.HTTP_200_OK)
        else:
            # 로그인 폼을 보여주는 예시
            # 사실 API에서 폼을 그대로 반환하는 것은 권장되지 않지만, 여기서는 예시로 반환
            return Response({"message": "Please log in", "form": "AuthenticationForm"}, status=status.HTTP_200_OK)
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        
        if not username or not password:
            return Response({"error": "Username and password are required"}, status=status.HTTP_400_BAD_REQUEST)
        
        # 사용자 인증
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # 세션 생성
            return Response({"message": "Login successful"}, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

# views.py
from django.contrib.auth import logout
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class LogoutView(APIView):
    def post(self, request):
        logout(request)  # 세션 종료
        return Response({"message": "Logout successful"}, status=status.HTTP_200_OK)

from django.contrib.auth.models import User

class SignupView(APIView):
    def get(self, request):
        # 회원가입 폼을 반환 (여기서는 폼을 실제로 반환하지 않고 메시지만 반환)
        return Response({"message": "Please sign up", "form": "UserCreationForm"}, status=status.HTTP_200_OK)

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        email = request.data.get("email", "")

        if not username or not password:
            return Response({"error": "Username and password are required"}, status=status.HTTP_400_BAD_REQUEST)

        # 사용자 생성
        try:
            user = User.objects.create_user(username=username, password=password, email=email)
            return Response({"message": "Signup successful"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)