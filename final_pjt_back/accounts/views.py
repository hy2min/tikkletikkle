from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view,permission_classes
from django.shortcuts import get_object_or_404, redirect
from products.serializers import DepositProductsSerializer, SavingProductsSerializer


from .models import Profile, User
from .serializers import ProfileSerializer


# 프로필 조회 + 생성 + 수정 (GET, POST, PUT)
class ProfileView(generics.GenericAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return Profile.objects.filter(user=self.request.user).first()

    def get(self, request):
        profile = self.get_object()
        if not profile:
            return Response({'profile_exists': False, 'nickname': request.user.nickname}, status=status.HTTP_200_OK)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def post(self, request):
        if self.get_object():
            return Response({'detail': 'Profile already exists.'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def put(self, request):
        profile = get_object_or_404(Profile, user=request.user)
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


# 아이디 중복 확인
class CheckUsernameView(generics.GenericAPIView):
    permission_classes = [AllowAny]

    def get(self, request):
        username = request.query_params.get('username')
        if not username:
            return Response({'detail': '아이디를 입력하세요.'}, status=status.HTTP_400_BAD_REQUEST)
        exists = User.objects.filter(username=username).exists()
        return Response({'exists': exists})


# 닉네임 중복 확인
class CheckNicknameView(generics.GenericAPIView):
    permission_classes = [AllowAny]

    def get(self, request):
        nickname = request.query_params.get('nickname')
        if not nickname:
            return Response({'detail': '닉네임을 입력하세요.'}, status=status.HTTP_400_BAD_REQUEST)
        exists = User.objects.filter(nickname=nickname).exists()
        return Response({'exists': exists})


# 닉네임 변경
class ChangeNicknameView(generics.UpdateAPIView):
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        user = request.user
        nickname = request.data.get('nickname')

        if not nickname:
            return Response({'detail': '닉네임을 입력하세요.'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.exclude(pk=user.pk).filter(nickname=nickname).exists():
            return Response({'detail': '이미 사용 중인 닉네임입니다.'}, status=status.HTTP_400_BAD_REQUEST)

        user.nickname = nickname
        user.save()
        return Response({'nickname': user.nickname}, status=status.HTTP_200_OK)


def social_login_redirect_view(request):
    user = request.user
    if user.is_authenticated:
        token, _ = Token.objects.get_or_create(user=user)
        return redirect(f'/social/callback?token={token.key}')
    return redirect('/login')

# class SocialLoginCallbackRedirectView(OAuth2CallbackView):
#     def dispatch(self, request, *args, **kwargs):
#         # Allauth 기본 처리
#         response = super().dispatch(request, *args, **kwargs)

#         # 로그인 성공 여부 확인
#         user = request.user
#         if user.is_authenticated:
#             token, _ = Token.objects.get_or_create(user=user)
#             return redirect(f'http://localhost:5173/accounts/{kwargs["provider"]}/callback?token={token.key}')

#         # 실패 시 로그인 페이지로 이동
#         return redirect('http://localhost:5173/login')


    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def liked_products(request):
    profile = Profile.objects.filter(user=request.user).first()
    if not profile:
        return Response({'detail': '프로필이 없습니다.'}, status=400)

    deposits = profile.like_deposit_products.all()
    savings = profile.like_saving_products.all()

    deposit_data = DepositProductsSerializer(deposits, many=True, context={'request': request}).data
    saving_data = SavingProductsSerializer(savings, many=True, context={'request': request}).data

    return Response({
        'deposit_likes': deposit_data,
        'saving_likes': saving_data
    })
