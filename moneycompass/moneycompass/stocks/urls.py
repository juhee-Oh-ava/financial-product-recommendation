from django.contrib import admin
from django.urls import path
from . import views

app_name = 'stocks'
urlpatterns = [
    path('', views.index, name='index'),
    path('news/', views.stock_news, name='stock_news'),
    path('<int:pk>/', views.detail_news, name='detail_news'),
    path('youtube/', views.youtube_search, name='youtube_search'),
    path('youtube/detail/', views.youtube_video_detail),
]
