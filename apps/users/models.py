from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class CustomUser(AbstractUser):
    avatar = models.ImageField(upload_to='avatars/%Y/%m/%d', null=True, blank=True, verbose_name='Аватарка')
    email = models.EmailField(unique=True, verbose_name='Электронная почта')
    phone = PhoneNumberField(blank=True, null=True, unique=True, verbose_name='Номер телефона')

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.username} ({self.email})'