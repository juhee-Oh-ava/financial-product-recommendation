from django.db import models
from django.conf import settings

# 정기예금 상품
class DepositProduct(models.Model):
    fin_prdt_cd = models.CharField()   # 금융상품 코드
    fin_prdt_nm = models.CharField()   # 금융 상품명
    fin_co_no = models.CharField()     # 금융회사 코드
    kor_co_nm = models.CharField()     # 금융회사 명
    join_deny = models.CharField()     # 가입제한 (1:제한없음, 2:서민전용, 3:일부제한)
    join_member = models.CharField()   # 가입대상
    join_way = models.CharField()      # 가입 방법
    spcl_cnd = models.CharField()      # 우대조건
    etc_note = models.CharField()      # 기타 유의사항
    like_users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_deposits', blank=True)

class DepositOption(models.Model):
    deposit_product= models.ForeignKey(
        DepositProduct,
        on_delete=models.CASCADE,
        related_name="options"
    )
    intr_rate_type = models.CharField()             # 저축 금리 유형
    intr_rate_type_nm = models.CharField()          # 저축 금리 유형명
    save_trm = models.CharField()                   # 저축 기간 (단위: 개월)
    intr_rate = models.DecimalField(
        max_digits=5, decimal_places=2, null=True
        )                                           # 저축 금리 (소수점 2자리)
    intr_rate2 = models.DecimalField(
        max_digits=5, decimal_places=2, null=True
        )                                           # 최고 우대금리 (소수점 2자리)
    

# 적금 상품
class SavingProduct(models.Model):
    fin_prdt_cd = models.CharField()    # 금융상품 코드
    fin_prdt_nm = models.CharField()    # 금융 상품명
    fin_co_no = models.CharField()      # 금융회사 코드
    kor_co_nm = models.CharField()      # 금융회사 명
    join_deny = models.CharField()      # 가입제한 (1:제한없음, 2:서민전용, 3:일부제한)
    join_member = models.CharField()    # 가입대상
    join_way = models.CharField()       # 가입 방법
    spcl_cnd = models.CharField()       # 우대조건
    etc_note = models.CharField()       # 기타 유의사항
    like_users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_savings', blank=True)

class SavingOption(models.Model):
    saving_product= models.ForeignKey(
        SavingProduct,
        on_delete=models.CASCADE,
        related_name="options"
    )
    intr_rate_type = models.CharField()                     # 저축 금리 유형
    intr_rate_type_nm = models.CharField()                  # 저축 금리 유형명
    save_trm = models.CharField()                           # 저축 기간 (단위: 개월)
    intr_rate = models.DecimalField(
        max_digits=5, decimal_places=2, null=True
        )                                                   # 저축 금리 (소수점 2자리)
    intr_rate2 = models.DecimalField(
        max_digits=5, decimal_places=2, null=True
        )                                                   # 최고 우대금리 (소수점 2자리)
    rsrv_type = models.CharField()                          # 적립 유형
    rsrv_type_nm = models.CharField()                       # 적립 유형명


# 연금저축 상품
class AnnuitySavingProduct(models.Model):
    dcls_month = models.CharField(max_length=6)     # 공시 제출월 [YYYYMM]
    fin_co_no = models.CharField()                  # 금융회사 코드
    kor_co_nm = models.CharField()                  # 금융회사 명
    fin_prdt_cd = models.CharField()                # 금융상품 코드
    fin_prdt_nm = models.CharField()                # 금융 상품명
    join_way = models.CharField()                   # 가입 방법
    pnsn_kind = models.CharField()                  # 연금종류
    pnsn_kind_nm = models.CharField()               # 연금종류명
    prdt_type = models.CharField()                  # 상품유형
    prdt_type_nm = models.CharField()               # 상품유형명

    btrm_prft_rate_1 = models.DecimalField(max_digits=5, decimal_places=2, null=True)     # 과거 수익률1(전년도) [소수점 2자리]
    btrm_prft_rate_2 = models.DecimalField(max_digits=5, decimal_places=2, null=True)     # 과거 수익률2(전전년도) [소수점 2자리]
    btrm_prft_rate_3 = models.DecimalField(max_digits=5, decimal_places=2, null=True)     # 과거 수익률3(전전전년도) [소수점 2자리]

    sale_co = models.CharField()                    # 판매사 
    like_users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_annuities', blank=True)

class AnnuitySavingOption(models.Model):
    annuity_saving_product= models.ForeignKey(
        AnnuitySavingProduct,
        on_delete=models.CASCADE,
        related_name="options"
    )
    pnsn_recp_trm = models.CharField()          # 연금 수령 기간의 약어 (A, B, C 등)
    pnsn_recp_trm_nm = models.CharField()       # 연금 수령 기간 이름 (예: 10년 확정)
    pnsn_entr_age = models.CharField()          # 연금 가입 시 나이
    pnsn_entr_age_nm = models.CharField()       # 연금 가입 시 나이 (세)
    mon_paym_atm = models.CharField()           # 월 납입 횟수
    mon_paym_atm_nm = models.CharField()        # 월 납입 금액 (원)
    paym_prd = models.CharField()               # 납입 기간
    paym_prd_nm = models.CharField()            # 납입 기간 (년)
    pnsn_strt_age = models.CharField()          # 연금 지급 시작 나이
    pnsn_strt_age_nm = models.CharField()       # 연금 지급 시작 나이 (세)
    pnsn_recp_amt = models.IntegerField()       # 연금 수령 금액                 


from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class ProductRecommendation(models.Model):
    # JSON의 "id": 1 을 실제 DB의 PK로 쓰도록 설정
    id = models.IntegerField(primary_key=True) 
    
    # User 모델과의 관계 (related_name을 주어 충돌 방지)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='product_recommendations'
    )
    
    product_name = models.CharField(max_length=255)
    user_gender = models.CharField(max_length=20, null=True, blank=True)
    personality = models.CharField(max_length=50, null=True, blank=True)
    salary_range = models.CharField(max_length=100, null=True, blank=True)
    main_bank = models.CharField(max_length=100, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
