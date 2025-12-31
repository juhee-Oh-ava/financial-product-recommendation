from django.db import models

class DepositProduct(models.Model):
    # 기준일자
    bse_dt = models.DateField()

    # 상품 정보
    prd_nm = models.CharField(max_length=100)
    prd_otl = models.TextField()

    # 가입 조건
    jin_tgt_cone = models.CharField(max_length=60)
    prd_jin_ppo = models.CharField(max_length=60)
    prd_jin_chn_cone = models.CharField(max_length=100)

    # 금리 / 기간
    hit_irt_cnd_cone = models.CharField(max_length=60)
    prd_jin_trm_cone = models.CharField(max_length=60)

    # 관리용 필드
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # 동일 기준일 + 동일 상품명 중복 방지
        unique_together = ("bse_dt", "prd_nm")
        ordering = ["-bse_dt"]

    def __str__(self):
        return f"{self.prd_nm} ({self.bse_dt})"
