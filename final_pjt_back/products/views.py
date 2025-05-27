import os, requests
from dotenv import load_dotenv
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_list_or_404, get_object_or_404 
from accounts.models import Profile
from .models import DepositProducts, DepositOptions, SavingProducts, SavingOptions
from .serializers import DepositProductWithOptionsSerializer, DepositProductsSerializer, DepositOptionSerializer, SavingProductsSerializer, SavingOptionSerializer

load_dotenv()
# Create your views here.
API_KEY  = os.getenv("API_KEY")


@api_view(['GET'])
def save_deposit_products(request):
    URL = f"http://finlife.fss.or.kr/finlifeapi/depositProductsSearch.json?auth={API_KEY}&topFinGrpNo=020000&pageNo=1"
    # API 요청
    response = requests.get(URL)
    data = response.json()

    # API 응답에서 'result' > 'baseList' 추출
    base_list = data["result"]["baseList"]
    option_list = data["result"]["optionList"]

     # 1. 상품 저장 (중복 방지)
    for item in base_list:
        fin_prdt_cd = item['fin_prdt_cd']
        if DepositProducts.objects.filter(fin_prdt_cd=fin_prdt_cd).exists():
            continue  # 이미 존재하면 skip

        product_serializer = DepositProductsSerializer(data={
            'fin_prdt_cd': fin_prdt_cd,
            'kor_co_nm': item['kor_co_nm'],
            'fin_prdt_nm': item['fin_prdt_nm'],
            'etc_note': item['etc_note'],
            'join_deny': int(item['join_deny']),
            'join_member': item['join_member'],
            'join_way': item['join_way'],
            'spcl_cnd': item['spcl_cnd'],
        })
        if product_serializer.is_valid():
            product_serializer.save()

    # 2. 옵션 저장 (중복 방지)
    for option in option_list:
        fin_prdt_cd = option['fin_prdt_cd']
        try:
            product = DepositProducts.objects.get(fin_prdt_cd=fin_prdt_cd)
        except DepositProducts.DoesNotExist:
            continue

        save_trm = int(option.get('save_trm') or 0)
        intr_rate = float(option.get('intr_rate') or 0)
        intr_rate2 = float(option.get('intr_rate2') or 0)

        # 중복 체크
        if DepositOptions.objects.filter(
            product=product,
            save_trm=save_trm,
            intr_rate=intr_rate,
            intr_rate2=intr_rate2,
            intr_rate_type_nm=option['intr_rate_type_nm'],
        ).exists():
            continue

        option_serializer = DepositOptionSerializer(data={
            'save_trm': save_trm,
            'intr_rate': intr_rate,
            'intr_rate2': intr_rate2,
            'intr_rate_type_nm': option['intr_rate_type_nm']
        })
        if option_serializer.is_valid():
            option_serializer.save(product=product)

    return Response({'message': '저장 완료'}, status=status.HTTP_201_CREATED)



@api_view(['GET'])
def deposit_products(request):
    if request.method == 'GET':
        products = DepositProducts.objects.all()
        if not products:
            return Response([], status=200)
        serializer = DepositProductsSerializer(products, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
@api_view(['GET'])
def deposit_product_options(request, fin_prdt_cd):
    product = get_object_or_404(DepositProducts, fin_prdt_cd=fin_prdt_cd)
    serializer  = DepositProductsSerializer(product, context={'request': request})
    return Response(serializer.data)

# 적금

@api_view(['GET'])
def save_saving_products(request):
    URL = f"http://finlife.fss.or.kr/finlifeapi/savingProductsSearch.json?auth={API_KEY}&topFinGrpNo=020000&pageNo=1"
    # API 요청
    response = requests.get(URL)
    data = response.json()

    # API 응답에서 'result' > 'baseList' 추출
    base_list = data["result"]["baseList"]
    option_list = data["result"]["optionList"]

     # 1. 상품 저장 (중복 방지)
    for item in base_list:
        fin_prdt_cd = item['fin_prdt_cd']
        if SavingProducts.objects.filter(fin_prdt_cd=fin_prdt_cd).exists():
            continue  # 이미 존재하면 skip

        product_serializer = SavingProductsSerializer(data={
            'fin_prdt_cd': fin_prdt_cd,
            'kor_co_nm': item['kor_co_nm'],
            'fin_prdt_nm': item['fin_prdt_nm'],
            'etc_note': item['etc_note'],
            'join_deny': int(item['join_deny']),
            'join_member': item['join_member'],
            'join_way': item['join_way'],
            'spcl_cnd': item['spcl_cnd'],
        })
        if product_serializer.is_valid():
            product_serializer.save()

    # 2. 옵션 저장 (중복 방지)
    for option in option_list:
        fin_prdt_cd = option['fin_prdt_cd']
        try:
            product = SavingProducts.objects.get(fin_prdt_cd=fin_prdt_cd)
        except SavingProducts.DoesNotExist:
            continue

        save_trm = int(option.get('save_trm') or 0)
        intr_rate = float(option.get('intr_rate') or 0)
        intr_rate2 = float(option.get('intr_rate2') or 0)

        # 중복 체크
        if SavingOptions.objects.filter(
            product=product,
            save_trm=save_trm,
            intr_rate=intr_rate,
            intr_rate2=intr_rate2,
            intr_rate_type_nm=option['intr_rate_type_nm'],
        ).exists():
            continue

        option_serializer = SavingOptionSerializer(data={
            'save_trm': save_trm,
            'intr_rate': intr_rate,
            'intr_rate2': intr_rate2,
            'intr_rate_type_nm': option['intr_rate_type_nm']
        })
        if option_serializer.is_valid():
            option_serializer.save(product=product)

    return Response({'message': '저장 완료'}, status=status.HTTP_201_CREATED)



@api_view(['GET'])
def saving_products(request):
    if request.method == 'GET':
        products = SavingProducts.objects.all()
        if not products:
            return Response([], status=200) 
        serializer = SavingProductsSerializer(products, many=True, context={'request': request})
        return Response(serializer.data,status=status.HTTP_200_OK)
    
@api_view(['GET'])
def saving_product_options(request, fin_prdt_cd):
    product = get_object_or_404(SavingProducts, fin_prdt_cd=fin_prdt_cd)
    serializer  = SavingProductsSerializer(product, context={'request': request})
    return Response(serializer.data)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_like_product(request, product_type, product_id):
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        return Response({'error': '프로필이 없습니다.'}, status=400)

    if product_type == 'deposit':
        product = get_object_or_404(DepositProducts, id=product_id)
        liked_set = profile.like_deposit_products
    elif product_type == 'saving':
        product = get_object_or_404(SavingProducts, id=product_id)
        liked_set = profile.like_saving_products
    else:
        return Response({'error': 'Invalid product type'}, status=400)

    if product in liked_set.all():
        liked_set.remove(product)
        return Response({'message': '찜 취소 완료'})
    else:
        liked_set.add(product)
        return Response({'message': '찜 추가 완료'})
