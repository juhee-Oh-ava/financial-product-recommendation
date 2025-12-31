from rest_framework import serializers
from django.contrib.auth import get_user_model
from posts.serializers import PostSimpleSerializer 

User = get_user_model()

class UserDetailsSerializer(serializers.ModelSerializer):
    # 1. 작성한 글 목록 (안전하게 source='post_set' 사용)
    my_posts = PostSimpleSerializer(source='post_set', many=True, read_only=True)
    liked_posts = PostSimpleSerializer(source='like_posts', many=True, read_only=True)

    class Meta:
        model = User
        # 모든 필드를 하나의 튜플에 다 모았습니다.
        fields = (
            'id', 'username', 'email', 'nickname', 'phone', 
            'age', 'user_gender', 'personality', 'main_bank', 
            'salary_range', 'acorns', 'my_posts', 'liked_posts', 'is_superuser'
        )
        # 수정 불가능한 필드들
        read_only_fields = ('username', 'acorns', 'my_posts', 'liked_posts')