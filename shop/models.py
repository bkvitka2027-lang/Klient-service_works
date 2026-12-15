# shop/models.py
from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва категорії")
    description = models.TextField(blank=True, null=True, verbose_name="Опис")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"


class Instrument(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='instruments', verbose_name="Категорія")
    name = models.CharField(max_length=200, verbose_name="Назва інструменту")
    description = models.TextField(verbose_name="Опис")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    stock = models.PositiveIntegerField(default=0, verbose_name="Кількість на складі")
    image = models.ImageField(upload_to='instruments/', blank=True, null=True, verbose_name="Фото")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата додавання")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Інструмент"
        verbose_name_plural = "Інструменти"


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'В обробці'),
        ('paid', 'Оплачено'),
        ('shipped', 'Відправлено'),
        ('cancelled', 'Скасовано'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Покупець")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата замовлення")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Статус")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Загальна сума")

    def __str__(self):
        return f"Замовлення №{self.id} - {self.user.username}"

    class Meta:
        verbose_name = "Замовлення"
        verbose_name_plural = "Замовлення"