from rest_framework import serializers
from .models import Post, Comment
from django.contrib.auth import get_user_model

User = get_user_model()

class CommentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    like_count = serializers.IntegerField(source='like_users.count', read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'username', 'content', 'created_at', 'user', 'like_count', 'like_users')
        read_only_fields = ('user', 'post', 'like_users')

class PostSerializer(serializers.ModelSerializer):
    # 1. 작성자의 이름을 가져오기 위한 필드 (읽기 전용)
    username = serializers.CharField(source='user.username', read_only=True)
    
    # 2. 좋아요 개수를 세기 위한 필드 (읽기 전용)
    like_count = serializers.IntegerField(source='like_users.count', read_only=True)
    
    # 3. 현재 로그인한 사람이 이 글을 좋아하는지 여부 (선택 사항)
    is_liked = serializers.SerializerMethodField()

    comments = CommentSerializer(many=True, read_only=True)
    comment_count = serializers.IntegerField(source='comments.count', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Post
        # Vue에 보내줄 데이터 목록
        fields = ('id', 'user', 'username', 'title', 'content', 'created_at', 'updated_at', 'like_count', 'is_liked', 'like_users', 'comments', 'comment_count')
        # user는 자동으로 저장되므로 입력값에서 제외
        read_only_fields = ('user', 'like_users')

    # 현재 사용자가 좋아요를 눌렀는지 확인하는 로직
    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.like_users.filter(pk=request.user.pk).exists()
        return False


# 커뮤니티 글 목록용
class PostListSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    like_count = serializers.IntegerField(source='like_users.count', read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'username', 'title', 'created_at', 'like_count')


# 마이페이지 목록용
class PostSimpleSerializer(serializers.ModelSerializer):
    like_count = serializers.IntegerField(source='like_users.count', read_only=True)
    class Meta:
        model = Post
        fields = ('id', 'title', 'created_at', 'like_count')

