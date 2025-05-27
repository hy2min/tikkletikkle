from django.db import models

class BaseProducts(models.Model):
    fin_prdt_cd = models.TextField(unique=True)
    kor_co_nm = models.TextField()
    fin_prdt_nm = models.TextField()
    etc_note = models.TextField()
    join_deny = models.IntegerField()
    join_member = models.TextField()
    join_way = models.TextField()
    spcl_cnd = models.TextField()

    
    class Meta:
        abstract = True

class BaseOptions(models.Model):
    intr_rate_type_nm = models.CharField(max_length=100)
    intr_rate = models.FloatField()
    intr_rate2 = models.FloatField()
    save_trm = models.IntegerField()

    class Meta:
        abstract = True

class DepositProducts(BaseProducts):
    max_interest_rate = models.FloatField(default=0.0)

class SavingProducts(BaseProducts):
    max_interest_rate = models.FloatField(default=0.0)


class DepositOptions(BaseOptions):
    product = models.ForeignKey(
        DepositProducts,
        on_delete=models.CASCADE,
        related_name='options'
        )

class SavingOptions(BaseOptions):
    product = models.ForeignKey(
        SavingProducts, 
        on_delete=models.CASCADE,
        related_name='options'
        )
    