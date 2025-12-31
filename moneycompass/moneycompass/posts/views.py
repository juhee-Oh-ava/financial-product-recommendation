from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Post, Comment
from .serializers import PostSerializer, PostListSerializer, CommentSerializer

@api_view(['GET', 'POST'])
def post_list_create(request):
    # 글 목록 조회
    if request.method == 'GET':
        posts = Post.objects.all().order_by('-created_at')
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)

    # 글 작성 (도토리 지급 핵심!)
    elif request.method == 'POST':
        if not request.user.is_authenticated:
            return Response({'error': '로그인이 필요합니다.'}, status=401)
            
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            # 1. 글 저장
            post = serializer.save(user=request.user)
            
            # 2. 도토리 지급 (작성자에게 +10)
            user = request.user
            user.acorns += 10
            user.save()
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
@api_view(['GET'])
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    # context를 넣어주면 Serializer에서 request.user에 접근 가능해집니다.
    serializer = PostListSerializer(posts, many=True, context={'request': request})
    return Response(serializer.data)

@api_view(['GET', 'PUT', 'DELETE'])
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'GET':
        serializer = PostSerializer(post)
        return Response(serializer.data)
    
    # 수정 및 삭제는 작성자 본인만 가능
    if post.user != request.user:
        return Response({'error': '권한이 없습니다.'}, status=403)

    elif request.method == 'PUT':
        if request.user != post.user:
            return Response(status=403)
        serializer = PostSerializer(post, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)

    elif request.method == 'DELETE':
        if request.user != post.user:
            return Response(status=403)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def post_likes(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # 이미 좋아요를 누른 유저라면 취소, 아니면 추가
    if post.like_users.filter(pk=request.user.pk).exists():
        post.like_users.remove(request.user)
        is_liked = False
    else:
        post.like_users.add(request.user)
        is_liked = True
    
    return Response({'is_liked': is_liked, 'count': post.like_users.count()})

#  댓글 생성 함수
@api_view(['POST'])
@permission_classes([IsAuthenticated]) # 로그인한 사람만 작성 가능
def comment_create(request, post_pk):
    post = get_object_or_404(Post, pk=post_pk)
    serializer = CommentSerializer(data=request.data)
    
    if serializer.is_valid(raise_exception=True):
        # 유저와 포스트 정보를 수동으로 연결하여 저장
        serializer.save(user=request.user, post=post)
        
        # 도토리 지급! 댓글 쓰면 2개 적립
        user = request.user
        user.acorns += 2
        user.save()
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def comment_delete(request, comment_pk):
    comment = get_object_or_404(Comment, pk=comment_pk)
    if comment.user != request.user:
        return Response({'error': '권한이 없습니다.'}, status=403)
    
    comment.delete()
    return Response({'message': '댓글이 삭제되었습니다.'}, status=204)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def comment_like(request, comment_pk):
    comment = get_object_or_404(Comment, pk=comment_pk)
    user = request.user
    
    if comment.like_users.filter(pk=user.pk).exists():
        comment.like_users.remove(user)
        is_liked = False
    else:
        comment.like_users.add(user)
        is_liked = True
    
    return Response({'is_liked': is_liked, 'like_count': comment.like_users.count()})