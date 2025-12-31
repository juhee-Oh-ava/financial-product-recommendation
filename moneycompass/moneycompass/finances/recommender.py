from django.db.models import Count, Avg, Q
from .models import ProductRecommendation, DepositProduct, DepositOption, SavingProduct, SavingOption, AnnuitySavingProduct

def get_similar_user_recommendations(user):
    print(f"\n" + "="*50)
    print(f"🚀 [{user.username}] 님을 위한 맞춤형 알고리즘 분석 시작")
    print(f"👉 정보: 연봉({user.salary_range}) | 성향({user.personality}) | 나이({user.age})")
    print("="*50)
    
    user_salary_group = user.salary_range
    user_personality = user.personality
    user_age = user.age

    candidate_recommendations = ProductRecommendation.objects.filter(
        salary_range=user_salary_group
    ).values('product_name').annotate(
        count=Count('product_name'),
        avg_age=Avg('age')
    )

    weighted_products = []

    for item in candidate_recommendations:
        name = item['product_name']
        
        # 1. 예금에서 먼저 찾기
        product = DepositProduct.objects.filter(fin_prdt_nm=name).first()
        if not product:
            # 2. 예금에 없으면 적금에서 찾기
            product = SavingProduct.objects.filter(fin_prdt_nm=name).first()
        if not product:
            # 3. 적금에도 없으면 연금에서 찾기
            product = AnnuitySavingProduct.objects.filter(fin_prdt_nm=name).first()
            
            
        if product:
            weight = 0
            p_score = 0
            duration_score = 0
            age_score = 0
            
            # 옵션 정보 가져오기
            options = None
            if isinstance(product, DepositProduct):
                options = DepositOption.objects.filter(deposit_product=product)
            elif isinstance(product, SavingProduct):
                options = SavingOption.objects.filter(saving_product=product)

            if options:
                avg_rate = options.aggregate(Avg('intr_rate'))['intr_rate__avg'] or 0
                
                # 1. 금리 가중치
                if user_personality == '보수적':
                    if avg_rate < 2.0: p_score = 30
                    elif avg_rate < 2.5: p_score = 15
                elif user_personality == '안정적':
                    if 2.0 <= avg_rate < 2.5: p_score = 30
                    else: p_score = 10
                elif user_personality == '공격적':
                    if avg_rate >= 2.5: p_score = 30
                    elif avg_rate >= 2.0: p_score = 15
                weight += p_score

                # 2. 기간 가중치
                has_6m = options.filter(save_trm='6').exists()
                has_12m = options.filter(save_trm='12').exists()
                if user_personality == '보수적' and has_6m: duration_score = 20
                elif user_personality == '안정적' and has_12m: duration_score = 20
                elif user_personality == '공격적' and (not has_6m and has_12m): duration_score = 20
                weight += duration_score

            # 3. 나이 및 인기 점수
            if item['avg_age']:
                age_diff = abs(user_age - item['avg_age'])
                age_score = int(max(0, 15 - age_diff))
            weight += age_score
            weight += item['count']

            # 디버깅용: 계산 과정 저장
            weighted_products.append({
                'product': product,
                'total_weight': weight,
                'p_score': p_score,
                'd_score': duration_score,
                'a_score': age_score,
                'popularity': item['count']
            })

    # 가중치 정렬 및 상위 5개 추출
    weighted_products.sort(key=lambda x: x['total_weight'], reverse=True)
    top_5_weighted = weighted_products[:5]

    # --- [로그 출력부] ---
    print(f"\n✨ 분석 완료! 상위 {len(top_5_weighted)}개 상품 리스트:")
    print("-" * 80)
    print(f"{'순위':<3} | {'상품명':<20} | {'총점':<5} | {'금리점수':<5} | {'기간점수':<5} | {'나이':<5} | {'인기':<5}")
    print("-" * 80)
    
    for i, data in enumerate(top_5_weighted, 1):
        p = data['product']
        print(f"{i:<4} | {p.fin_prdt_nm[:18]:<20} | {data['total_weight']:<7} | {data['p_score']:<9} | {data['d_score']:<9} | {data['a_score']:<7} | {data['popularity']:<5}")
    
    print("-" * 80)
    print(f"✅ 최종 추천 완료\n")

    return [item['product'] for item in top_5_weighted]