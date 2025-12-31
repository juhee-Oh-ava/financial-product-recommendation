from django.urls import path
from . import views

app_name = "chatbot"
urlpatterns = [
    # Vue에서 http://127.0.0.1:8000/chatbot/api/ 로 요청하게 됩니다.
    path("api/", views.chatbot_api, name="api"),
]