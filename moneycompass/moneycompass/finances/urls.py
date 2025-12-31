
from django.urls import path
from . import views

app_name = 'finances'
urlpatterns = [
    # 데이터 저장
    path('save_deposit_products/', views.save_deposit_products, name='save_deposit_products'),
    path('save_saving_products/', views.save_saving_products, name='save_saving_products'),
    path('save_annuity_saving_products/', views.save_annuity_saving_products, name='save_annuity_saving_products'),
    path('save_user_and_product_data/', views.save_user_and_product_data, name='save_user_and_product_data'),

    # 상품 목록 조회
    path('api/deposit-products/', views.deposit_product_list, name='deposit_product_list'),
    path('api/saving-products/', views.saving_product_list, name='saving_product_list'),
    path('api/annuity-products/', views.annuity_saving_product_list, name='annuity_product_list'),
    path('popular-products/', views.popular_products_view),

    # 상세 조회 API 경로들
    path('api/deposit-products/<int:product_pk>/', views.deposit_product_detail, name='deposit_detail'),
    path('api/saving-products/<int:product_pk>/', views.saving_product_detail, name='saving_detail'),
    path('api/annuity-products/<int:product_pk>/', views.annuity_product_detail, name='annuity_detail'),

    # 상품 찜하기
    path('like/<str:product_type>/<int:product_id>/', views.like_product),
    path('my-likes/', views.my_liked_products),

    # 상품 가입하기
    path('join/<str:product_type>/<int:product_id>/', views.join_product),
    path('join-cancel/<str:product_type>/<int:product_id>/', views.cancel_join_product),
    path('my-joined/', views.my_joined_products),

    # 페이지 렌더링
    path('products/', views.product_list_page, name='products_page'),
    path('products/<int:product_pk>/', views.product_detail_page, name='products_detail_page'),

    path('options/', views.option_list),
    path('options/<int:option_pk>', views.option_detail),

    # 맞춤 추천
    path('recommend/', views.product_recommend_view, name='product_recommend'),
]