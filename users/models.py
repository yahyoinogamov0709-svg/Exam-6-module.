from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class UserManager(BaseUserManager):
    def create_user(self, phone, password=None, fullname=''):
        if not phone:
            raise ValueError('Phone required')
        user = self.model(phone=phone)
        user.set_password(password)
        user.fullname = fullname
        user.save(using=self._db)
        return user
    def create_superuser(self, phone, password):
        user = self.create_user(phone, password)
        user.is_admin = True
        user.save(using=self._db)
        return user

class User(AbstractBaseUser):
    phone = models.CharField(max_length=20, unique=True)
    fullname = models.CharField(max_length=150, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = []
    objects = UserManager()
    def __str__(self): return self.phone
    @property
    def is_staff(self): return self.is_admin
