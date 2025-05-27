from rest_framework import serializers
from accounts.models import Profile
from .models import DepositOptions, DepositProducts, SavingOptions, SavingProducts

class DepositOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepositOptions
        fields = ['save_trm', 'intr_rate', 'intr_rate2', 'intr_rate_type_nm']

class DepositProductsSerializer(serializers.ModelSerializer):
    options = DepositOptionSerializer(many=True, read_only=True)  # ← 연결된 옵션 포함
    is_liked = serializers.SerializerMethodField()

    class Meta:
        model = DepositProducts
        fields = [
            'id', 'fin_prdt_cd', 'kor_co_nm', 'fin_prdt_nm',
            'etc_note', 'join_deny', 'join_member', 'join_way', 'spcl_cnd',
            'options', 'is_liked'
        ]

    def get_is_liked(self, obj):
        user = self.context['request'].user
        if not user.is_authenticated:
            return False
        profile = Profile.objects.filter(user=user).first()
        if not profile:
            return False
    
        return obj in profile.like_deposit_products.all()

class SavingOptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = SavingOptions
        fields = ['save_trm', 'intr_rate', 'intr_rate2', 'intr_rate_type_nm']
        read_only_fields = ['product',]

class SavingProductsSerializer(serializers.ModelSerializer):
    options = SavingOptionSerializer(many=True, read_only=True)  # ← 연결된 옵션 포함
    is_liked = serializers.SerializerMethodField()

    class Meta:
        model = SavingProducts
        fields = [
            'id', 'fin_prdt_cd', 'kor_co_nm', 'fin_prdt_nm',
            'etc_note', 'join_deny', 'join_member', 'join_way', 'spcl_cnd',
            'options', 'is_liked'
        ]
    def get_is_liked(self, obj):
        user = self.context['request'].user
        if not user.is_authenticated:
            return False
        profile = Profile.objects.filter(user=user).first()
        if not profile:
            return False
        
        return obj in profile.like_saving_products.all()




# 검색을 위한 시리얼라이저? 체크 필요
class DepositOptionFilteredSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepositOptions
        fields = ['save_trm', 'intr_rate', 'intr_rate2', 'intr_rate_type_nm']

class DepositProductWithOptionsSerializer(serializers.ModelSerializer):
    options = serializers.SerializerMethodField()

    class Meta:
        model = DepositProducts
        fields = '__all__'  # 또는 필요한 필드만 명시

    def get_options(self, obj):
        save_trm = self.context.get('save_trm')
        options = obj.options.filter(save_trm=save_trm)
        return DepositOptionFilteredSerializer(options, many=True).data