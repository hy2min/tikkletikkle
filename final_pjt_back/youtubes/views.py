from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Youtube
from .serializers import YoutubeSerializer


# GET: 저장된 영상 목록 조회
# POST: 새로운 영상 저장
class YoutubeListCreateView(generics.GenericAPIView):
    serializer_class = YoutubeSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        videos = user.saved_video.all().order_by('-id')

        # 페이지네이션 적용
        page = self.paginate_queryset(videos)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        # 페이지네이션 미적용 fallback
        serializer = self.get_serializer(videos, many=True)
        return Response(serializer.data)

    def post(self, request):
        user = request.user
        videoid = request.data.get('videoid')

        if not videoid:
            return Response({'detail': 'videoid is required.'}, status=status.HTTP_400_BAD_REQUEST)

        video = Youtube.objects.filter(videoid=videoid).first()
        if not video:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                video = serializer.save()
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        video.user.add(user)
        return Response({'detail': 'Video saved successfully.'}, status=status.HTTP_201_CREATED)


# DELETE: 저장된 영상 삭제
class YoutubeDeleteView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, videoid):
        user = request.user
        video = get_object_or_404(Youtube, videoid=videoid)

        if user in video.user.all():
            video.user.remove(user)
            if video.user.count() == 0:
                video.delete()
            return Response({'detail': 'Video removed.'}, status=status.HTTP_204_NO_CONTENT)
        return Response({'detail': 'This video is not in your list.'}, status=status.HTTP_400_BAD_REQUEST)
