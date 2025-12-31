from rest_framework import serializers
from .models import DepositProduct, DepositOption, SavingProduct, SavingOption, AnnuitySavingProduct, AnnuitySavingOption

# 정기예금 상품
class DepositOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepositOption
        fields = '__all__'

    # 금리가 비어있을 경우 -1로 저장
    def validate_intr_rate(self, value):
        if value in (None, "", " "):
            return -1
        return value

    def validate_intr_rate2(self, value):
        if value in (None, "", " "):
            return -1
        return value
    
class DepositProductSerializer(serializers.ModelSerializer):
    options = DepositOptionSerializer(many=True, read_only=True)

    class Meta:
        model = DepositProduct
        fields = '__all__'


# 적금 상품
class SavingOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavingOption
        fields = '__all__'

    # 금리가 비어있을 경우 -1로 저장
    def validate_intr_rate(self, value):
        if value in (None, "", " "):
            return -1
        return value

    def validate_intr_rate2(self, value):
        if value in (None, "", " "):
            return -1
        return value
    
class SavingProductSerializer(serializers.ModelSerializer):
    options = SavingOptionSerializer(many=True, read_only=True)

    class Meta:
        model = SavingProduct
        fields = '__all__'


# 연금저축 상품
class AnnuitySavingOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnnuitySavingOption
        fields = '__all__'
    
class AnnuitySavingProductSerializer(serializers.ModelSerializer):
    options = AnnuitySavingOptionSerializer(many=True, read_only=True)

    class Meta:
        model = AnnuitySavingProduct
        fields = '__all__'

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import ProductRecommendation

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        # JSON에 들어있는 필드와 Custom User의 필드들을 매칭합니다.
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'user_gender', 'personality', 'salary_range', 'main_bank', 'age']
        extra_kwargs = {
            'password': {'write_only': True} # 비밀번호는 읽기 불가 설정
        }

class ProductRecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductRecommendation
        fields = '__all__' # 모든 필드 포함