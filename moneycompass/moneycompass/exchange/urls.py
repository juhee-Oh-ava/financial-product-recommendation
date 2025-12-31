# exchange/urls.py
from django.urls import path
from . import views

app_name = 'exchange'
urlpatterns = [
    path('commodities/', views.commodity_list),
    path('get_rates/', views.get_exchange_rates),
]