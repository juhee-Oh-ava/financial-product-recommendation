from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    # GET: 목록 조회 / POST: 글 생성 (도토리 +10)
    path('', views.post_list_create, name='post_list_create'),
    
    # GET: 상세 조회 / PUT: 수정 / DELETE: 삭제
    path('<int:pk>/', views.post_detail, name='post_detail'),
    
    # POST: 좋아요 기능 (Toggle 방식)
    path('<int:pk>/likes/', views.post_likes, name='post_likes'),

    # POST: 댓글 생성 (Vue에서 보낸 /posts/1/comments/ 요청을 처리)
    path('<int:post_pk>/comments/', views.comment_create, name='comment_create'),

    path('comments/<int:comment_pk>/delete/', views.comment_delete),
    
    # POST: 댓글 좋아요 기능 (Vue에서 보낸 /posts/comments/1/likes/ 요청을 처리)
    path('comments/<int:comment_pk>/likes/', views.comment_like, name='comment_like'),
]