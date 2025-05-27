from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Case, When, IntegerField
from products.models import DepositProducts
from products.serializers import DepositProductsSerializer
from accounts.models import Profile
import random
from django.core.exceptions import ObjectDoesNotExist

def get_custom_products(profile):
    qs = DepositProducts.objects.all()

    # 예치기간 조건 (나이 기준)
    qs = qs.filter(options__save_trm__lte=12 if profile.age < 30 else 24)

    # 고소득자 금리 필터
    if profile.salary > 5000:
        qs = qs.filter(max_interest_rate__gte=3.0)

    # 선호 은행 우선 정렬
    if profile.preferred_bank:
        qs = qs.annotate(
            preferred_priority=Case(
                When(kor_co_nm=profile.preferred_bank, then=0),
                default=1,
                output_field=IntegerField()
            )
        ).order_by('preferred_priority', '-max_interest_rate')
    else:
        qs = qs.order_by('-max_interest_rate')

    return qs.distinct()


def get_popular_products():
    return DepositProducts.objects.order_by('-liked_by_users__count')[:10]


def get_high_rate_products():
    return DepositProducts.objects.order_by('-max_interest_rate')[:10]


def get_preferred_bank_products(profile):
    return DepositProducts.objects.filter(
        kor_co_nm=profile.preferred_bank
    ).order_by('-max_interest_rate')[:10]


def get_random_products():
    all_ids = list(DepositProducts.objects.values_list('id', flat=True))
    random_ids = random.sample(all_ids, min(10, len(all_ids)))
    return DepositProducts.objects.filter(id__in=random_ids)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommend_products(request):
    try:
        profile = request.user.profile
    except ObjectDoesNotExist:
        return Response({'error': '프로필이 존재하지 않습니다.'}, status=400)

    type = request.query_params.get('type', 'random')
    print(request.query_params)

    print(type)
    if type == 'popular':
        products = get_popular_products()
    elif type == 'highrate':
        products = get_high_rate_products()
    elif type == 'bank':
        products = get_preferred_bank_products(profile)
    elif type == 'custom':
        products = get_custom_products(profile)
    else:
        products = get_random_products()

    serializer = DepositProductsSerializer(products, many=True, context={'request': request})
    print(serializer.data)
    return Response(serializer.data)


