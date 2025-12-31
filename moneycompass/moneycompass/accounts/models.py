from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # 기본 제공: username, email, password
    user_gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], null=True, blank=True)
    nickname = models.CharField(max_length=50, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    age = models.IntegerField(default=20, null=True, blank=True)
    personality = models.CharField(max_length=50, null=True, blank=True) # 투자성향
    main_bank = models.CharField(max_length=50, null=True, blank=True)
    salary_range = models.CharField(max_length=50, null=True, blank=True)
    acorns = models.IntegerField(default=0) # 마일리지