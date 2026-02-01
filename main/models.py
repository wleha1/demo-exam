from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('user', 'Клиент'),
    ]

    full_name = models.CharField(max_length=50, verbose_name='ФИО')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user', verbose_name='Роль')

    def __str__(self):
        return f"{self.full_name} - {self.username}"


class Product(models.Model):
    sku = models.CharField(max_length=20, verbose_name='Артикул')
    name = models.CharField(max_length=100, verbose_name='Наименование товара')
    unit = models.CharField(max_length=10, verbose_name='Единица измерения')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    supplier = models.CharField(max_length=100, verbose_name='Поставщик')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    category = models.CharField(max_length=100, verbose_name='Категория товара')
    discount = models.IntegerField(default=0, verbose_name='Скидка %')
    quantity = models.IntegerField(default=0, verbose_name='Количество на складе')
    description = models.TextField(blank=True, verbose_name='Описание')
    photo = models.ImageField(upload_to='product/', blank=True, null=True, verbose_name='Фото')

    def __str__(self):
        return f"{self.sku} - {self.name}"