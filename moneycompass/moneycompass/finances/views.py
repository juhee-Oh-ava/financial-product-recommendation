import requests
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Max
from django.conf import settings
from django.shortcuts import render, get_object_or_404
from .models import DepositProduct, DepositOption, SavingProduct, SavingOption, AnnuitySavingProduct, AnnuitySavingOption, ProductRecommendation
from .serializers import DepositProductSerializer, DepositOptionSerializer, SavingProductSerializer, SavingOptionSerializer, AnnuitySavingProductSerializer, AnnuitySavingOptionSerializer

# 정기예금 상품 저장
@api_view(['GET'])
@permission_classes([IsAdminUser])
def save_deposit_products(request):
    url = settings.DEPOSIT_PRODUCT_URL
    params = {
        "auth": settings.FINANCES_API_KEY,
        "topFinGrpNo": "020000", 
        "pageNo": 1
    }
    response = requests.get(url, params=params).json()

    base_list = response['result']['baseList']
    option_list = response['result']['optionList']

    for product in base_list:
        if not DepositProduct.objects.filter(fin_prdt_cd=product['fin_prdt_cd']).exists():      # 이미 DB에 존재하는 상품인지 확인
            product_serializer = DepositProductSerializer(data=product)
            if product_serializer.is_valid():
                product_serializer.save()
            else:
                print(product_serializer.errors)

    for option in option_list:
        product = DepositProduct.objects.get(fin_prdt_cd=option["fin_prdt_cd"])     # 어떤 product에 속한 옵션인지 연결해야함
        option["deposit_product"] = product.id

        option_serializer = DepositOptionSerializer(data=option)
        if option_serializer.is_valid():
            option_serializer.save()
    return Response({"message": "정기예금 상품 데이터 저장 완료!"})

# 적금 상품 저장
@api_view(['GET'])
@permission_classes([IsAdminUser])
def save_saving_products(request):
    url = settings.SAVING_PRODUCT_URL
    params = {
        "auth": settings.FINANCES_API_KEY,
        "topFinGrpNo": "020000", 
        "pageNo": 1
    }
    response = requests.get(url, params=params).json()

    base_list = response['result']['baseList']
    option_list = response['result']['optionList']

    for product in base_list:
        if not SavingProduct.objects.filter(fin_prdt_cd=product['fin_prdt_cd']).exists():     
            product_serializer = SavingProductSerializer(data=product)
            if product_serializer.is_valid():
                product_serializer.save()
            else:
                print(product_serializer.errors)

    for option in option_list:
        product = SavingProduct.objects.get(fin_prdt_cd=option["fin_prdt_cd"])     
        option["saving_product"] = product.id

        option_serializer = SavingOptionSerializer(data=option)
        if option_serializer.is_valid():
            option_serializer.save()
    return Response({"message": "적금 상품 데이터 저장 완료!"})

# 저축연금 상품 저장
@api_view(['GET'])
@permission_classes([IsAdminUser])
def save_annuity_saving_products(request):
    url = settings.ANNUITY_SAVING_PRODUCT_URL
    params = {
        "auth": settings.FINANCES_API_KEY,
        "topFinGrpNo": "060000",    # 금융투자
    }

    # 1부터 10까지 반복하여 각 페이지 요청
    for page_no in range(1, 10):
        params["pageNo"] = page_no  # 페이지 번호 설정
        response = requests.get(url, params=params).json()

        base_list = response['result']['baseList']
        option_list = response['result']['optionList']

        for product in base_list:
            if not AnnuitySavingProduct.objects.filter(fin_prdt_cd=product['fin_prdt_cd']).exists():
                product_serializer = AnnuitySavingProductSerializer(data=product)
                if product_serializer.is_valid():
                    product_serializer.save()
                else:
                    print(product_serializer.errors)

        for option in option_list:
            product = AnnuitySavingProduct.objects.filter(fin_prdt_cd=option["fin_prdt_cd"]).first()
            if product:  # 상품이 존재할 때만 처리
                option["annuity_saving_product"] = product.id

                option_serializer = AnnuitySavingOptionSerializer(data=option)
                if option_serializer.is_valid():
                    option_serializer.save()
                else:
                    print(option_serializer.errors)

    return Response({"message": "연금저축 상품 데이터 저장 완료!"})


#-----------------------------------------------------------------------------------------------------------------------------------
@api_view(['GET', 'POST'])
def deposit_product_list(request):
    if request.method == 'GET':
        products = DepositProduct.objects.all()
        serializer = DepositProductSerializer(products, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = DepositProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
def product_list_page(request):
    # 데이터는 브라우저가 로드된 후 JavaScript(Axios)가 가져옴.
    return render(request, 'finances/products.html')
    

@api_view(['GET', 'DELETE', 'PATCH'])
def deposit_product_detail(request, product_pk):
    product = DepositProduct.objects.get(pk=product_pk)

    if request.method == 'GET':
        serializer = DepositProductSerializer(product)
        return Response(serializer.data)
    
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    elif request.method == 'PATCH':
        serializer = DepositProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
def product_detail_page(request):
    return render(request, 'finances/product_detail.html')

    
@api_view(['GET'])
def option_list(request):
    options = DepositOption.objects.all()
    serializer = DepositOptionSerializer(options, many=True)
    return Response(serializer.data)

@api_view(['GET', 'PUT', 'DELETE'])
def option_detail(request, option_pk):
    option = DepositOption.objects.get(pk=option_pk)
    if request.method == 'GET':
        serializer = DepositOptionSerializer(option)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = DepositOptionSerializer(option, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
    
    elif request.method == 'DELETE':
        option.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
# 적금 상품 목록
@api_view(['GET'])
def saving_product_list(request):
    if request.method == 'GET':
        products = SavingProduct.objects.all()
        serializer = SavingProductSerializer(products, many=True)
        return Response(serializer.data)

# 연금저축 상품 목록 
@api_view(['GET'])
def annuity_saving_product_list(request):
    if request.method == 'GET':
        products = AnnuitySavingProduct.objects.all()
        serializer = AnnuitySavingProductSerializer(products, many=True)
        return Response(serializer.data)

# 적금 상세 조회
@api_view(['GET'])
def saving_product_detail(request, product_pk):
    try:
        product = SavingProduct.objects.get(pk=product_pk)
        serializer = SavingProductSerializer(product)
        return Response(serializer.data)
    except SavingProduct.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

# 연금저축 상세 조회
@api_view(['GET'])
def annuity_product_detail(request, product_pk):
    try:
        product = AnnuitySavingProduct.objects.get(pk=product_pk)
        serializer = AnnuitySavingProductSerializer(product)
        return Response(serializer.data)
    except AnnuitySavingProduct.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
# 금융 상품 찜하기
# 1. 좋아요 토글 (찜하기/취소)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_product(request, product_type, product_id):
    user = request.user
    
    # 상품 타입에 따라 모델 분기
    if product_type == 'deposit':
        product = get_object_or_404(DepositProduct, pk=product_id)
        if product.like_users.filter(pk=user.pk).exists():
            product.like_users.remove(user)
            liked = False
        else:
            product.like_users.add(user)
            liked = True
    elif product_type == 'saving':
        product = get_object_or_404(SavingProduct, pk=product_id)
        if product.like_users.filter(pk=user.pk).exists():
            product.like_users.remove(user)
            liked = False
        else:
            product.like_users.add(user)
            liked = True
    elif product_type == 'annuity':
        product = get_object_or_404(AnnuitySavingProduct, pk=product_id)
        if product.like_users.filter(pk=user.pk).exists():
            product.like_users.remove(user)
            liked = False
        else:
            product.like_users.add(user)
            liked = True
    else:
        return Response({'error': 'Invalid product type'}, status=400)
        
    return Response({'liked': liked, 'count': product.like_users.count()})

# 2. 내가 찜한 상품 목록 가져오기
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_liked_products(request):
    user = request.user
    liked_list = []
    
    # 예금
    for p in user.liked_deposits.all():
        data = DepositProductSerializer(p).data
        data['type'] = 'deposit'
        liked_list.append(data)
    # 적금
    for p in user.liked_savings.all():
        data = SavingProductSerializer(p).data
        data['type'] = 'saving'
        liked_list.append(data)
    # 연금
    for p in user.liked_annuities.all():
        data = AnnuitySavingProductSerializer(p).data
        data['type'] = 'annuity'
        liked_list.append(data)
        
    return Response(liked_list)

# 상품 가입하기
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def join_product(request, product_type, product_id):
    user = request.user
    
    # 가입하려는 상품 정보 가져오기 (상품명 확보용)
    if product_type == 'deposit':
        product = get_object_or_404(DepositProduct, pk=product_id)
    elif product_type == 'saving':
        product = get_object_or_404(SavingProduct, pk=product_id)
    elif product_type == 'annuity':
        product = get_object_or_404(AnnuitySavingProduct, pk=product_id)
    else:
        return Response({'error': '잘못된 상품 타입입니다.'}, status=400)

    # 이미 가입한 상품인지 확인 (중복 가입 방지)
    if ProductRecommendation.objects.filter(user=user, product_name=product.fin_prdt_nm).exists():
        return Response({'message': '이미 가입한 상품입니다.', 'status': 'exist'})

    # ID 생성 (기존 Max ID + 1)
    # 주의: id 필드가 AutoField가 아니라 IntegerField(primary_key=True)로 설정되어 있어서 수동 계산 필요
    max_id = ProductRecommendation.objects.aggregate(Max('id'))['id__max']
    new_id = (max_id + 1) if max_id is not None else 1

    # ProductRecommendation에 저장
    ProductRecommendation.objects.create(
        id=new_id,
        user=user,
        product_name=product.fin_prdt_nm,
        # 유저 정보 복사 (추천 알고리즘용 데이터 확보)
        user_gender=user.user_gender, # User 모델 필드명에 맞춰 수정하세요
        personality=user.personality,
        salary_range=user.salary_range,
        main_bank=user.main_bank,
        age=user.age
    )
    
    return Response({'message': '가입이 완료되었습니다!', 'status': 'success'})

# 상품 가입 취소하기
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def cancel_join_product(request, product_type, product_id):
    user = request.user
    
    # 1. 취소하려는 상품의 '이름'을 먼저 찾습니다.
    product = None
    if product_type == 'deposit':
        product = get_object_or_404(DepositProduct, pk=product_id)
    elif product_type == 'saving':
        product = get_object_or_404(SavingProduct, pk=product_id)
    elif product_type == 'annuity':
        product = get_object_or_404(AnnuitySavingProduct, pk=product_id)
    
    if not product:
        return Response({'error': '상품을 찾을 수 없습니다.'}, status=404)

    # 2. ProductRecommendation 테이블에서 해당 유저와 상품명의 기록을 찾아 삭제합니다.
    record = ProductRecommendation.objects.filter(user=user, product_name=product.fin_prdt_nm)
    
    if record.exists():
        record.delete()
        return Response({'message': '가입이 취소되었습니다.', 'status': 'deleted'})
    else:
        return Response({'message': '가입 내역이 없습니다.', 'status': 'not_found'})

# 내가 가입한 상품 목록 가져오기
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_joined_products(request):
    user = request.user
    # 내가 가입한 내역 가져오기
    records = ProductRecommendation.objects.filter(user=user)
    
    result = []
    for record in records:
        # 상품명으로 실제 상품 상세 정보(ID, Type 등) 역추적
        # (이름이 같은 상품이 예금/적금 양쪽에 있을 수 있으니 순서대로 찾음)
        product_info = None
        
        # 예금에서 찾기
        d_prod = DepositProduct.objects.filter(fin_prdt_nm=record.product_name).first()
        if d_prod:
            product_info = DepositProductSerializer(d_prod).data
            product_info['type'] = 'deposit'
        
        # 없으면 적금에서 찾기
        if not product_info:
            s_prod = SavingProduct.objects.filter(fin_prdt_nm=record.product_name).first()
            if s_prod:
                product_info = SavingProductSerializer(s_prod).data
                product_info['type'] = 'saving'
        
        # 없으면 연금에서 찾기
        if not product_info:
            a_prod = AnnuitySavingProduct.objects.filter(fin_prdt_nm=record.product_name).first()
            if a_prod:
                product_info = AnnuitySavingProductSerializer(a_prod).data
                product_info['type'] = 'annuity'

        # 찾았으면 리스트에 추가 (못 찾았으면 삭제된 상품일 수 있음)
        if product_info:
            result.append(product_info)

    return Response(result)

# 인기 상품 top3
@api_view(['GET'])
def popular_products_view(request):
    # ProductRecommendation 모델에서 가장 많이 등장한 상품명 TOP 3 추출
    popular_list = ProductRecommendation.objects.values('product_name') \
        .annotate(count=Count('product_name')) \
        .order_by('-count')[:3]
    
    result = []
    for item in popular_list:
        name = item['product_name']
        # 예금에서 먼저 찾고, 없으면 적금에서 찾음
        product = DepositProduct.objects.filter(fin_prdt_nm=name).first() or \
                  SavingProduct.objects.filter(fin_prdt_nm=name).first()
        
        if product:
            # 적절한 시리얼라이저 선택 (앞서 만든 로직 활용)
            if isinstance(product, DepositProduct):
                data = DepositProductSerializer(product).data
                data['type'] = 'deposit'
            else:
                data = SavingProductSerializer(product).data
                data['type'] = 'saving'
            result.append(data)

    if not result:
        default_products = DepositProduct.objects.all()[:3]
        for product in default_products:
            data = DepositProductSerializer(product).data
            data['type'] = 'deposit'
            result.append(data)

    return Response(result)

#------------------------------------------------------------------------------------------    
import json
import random
from django.conf import settings
from django.http import JsonResponse
from django.contrib.auth import get_user_model
from .models import ProductRecommendation
from .serializers import ProductRecommendationSerializer

User = get_user_model()

def save_user_and_product_data(request):
    if request.method not in ['GET', 'POST']:
        return JsonResponse({"status": "error", "message": "잘못된 요청입니다."}, status=400)

    json_file_path = settings.BASE_DIR / 'finances' / 'static' / 'data' / 'user_data.json'
    email_choices = ['naver.com', 'gmail.com', 'kakao.net', 'daum.net']
    
    try:
        with open(json_file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        
        saved_count = 0
        failed_count = 0
        
        # User 객체를 먼저 업데이트 또는 생성
        users = []
        product_recommendations = []

        for item in data:
            username = item.get("user")
            if not username:
                continue  # 유저명이 없으면 스킵

            try:
                json_age = int(item.get("age", 20))
            except (ValueError, TypeError):
                json_age = 20

            print(f'유저명: {username}, 나이 {json_age}')

            # 1. User 처리
            user, created = User.objects.update_or_create(
                username=username,
                defaults={
                    "email": f"{username}@{random.choice(email_choices)}",
                    "first_name": random.choice(['John', 'Alice', 'Bob', 'Jenny', 'Hally']),
                    "last_name" : random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones']),
                    "user_gender": item.get("user_gender"),
                    "personality": item.get("personality"),
                    "salary_range": item.get("salary_range"),
                    "main_bank": item.get("main_bank"),
                    "age": json_age
                }
            )
            
            if created:
                user.set_password('password1234')  # 비밀번호 설정 (암호화됨)
                user.save()  # 저장해야 비밀번호가 반영됨

            # 2. ProductRecommendation 객체 추가
            product_data = ProductRecommendation(
                id=item.get("id"),
                user=user,  # User 객체를 외래 키로 설정
                product_name=item.get("product_name", "Unknown Product"),
                user_gender=item.get("user_gender"),
                personality=item.get("personality"),
                salary_range=item.get("salary_range"),
                main_bank=item.get("main_bank"),
                age=json_age
            )
            product_recommendations.append(product_data)

        # 한 번에 DB에 저장
        ProductRecommendation.objects.bulk_create(product_recommendations)
        saved_count = len(product_recommendations)

        total_count = ProductRecommendation.objects.count()
        return JsonResponse({
            "status": "success", 
            "message": f"{saved_count}개의 데이터 저장 완료!",
            "total_in_db": total_count
        })
            
    except FileNotFoundError:
        return JsonResponse({"status": "error", "message": "JSON 파일을 찾을 수 없습니다."}, status=404)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)



from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .recommender import get_similar_user_recommendations
from .serializers import DepositProductSerializer 

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def product_recommend_view(request):
    user = request.user
    recommended_list = get_similar_user_recommendations(user)
    
    # 추천된 상품 모델이 섞여있을 수 있으므로 타입을 체크하며 시리얼라이즈 합니다.
    final_data = []
    for product in recommended_list:
        if isinstance(product, DepositProduct):
            data = DepositProductSerializer(product).data
            data['type'] = 'deposit' # 프론트에서 구분하기 쉽게 타입 추가
            final_data.append(data)
        elif isinstance(product, SavingProduct):
            data = SavingProductSerializer(product).data
            data['type'] = 'saving'
            final_data.append(data)
        elif isinstance(product, AnnuitySavingProduct):
            data = AnnuitySavingProductSerializer(product).data
            data['type'] = 'annuity'
            final_data.append(data)
    
    context = {
        'username': user.username,
        'products': final_data,
    }
    
    return Response(context)
