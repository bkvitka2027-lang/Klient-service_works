# shop/models.py
from django.db import models
from django.contrib.auth.models import User # Використовуємо вбудовану модель користувача Django

# 1. СУТНІСТЬ: Категорія (наприклад, "Гітари", "Синтезатори")
class Category(models.Model):
    # Поля таблиці:
    name = models.CharField(max_length=100, verbose_name="Назва категорії") # Рядок до 100 символів
    description = models.TextField(blank=True, null=True, verbose_name="Опис") # Довгий текст, може бути порожнім

    def __str__(self):
        # Цей метод каже Django: "Коли показуєш цю категорію, пиши її назву" (а не "Category object 1")
        return self.name

    class Meta:
        # Ці налаштування змінюють назви в адмінці (робимо їх українською)
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"


# 2. СУТНІСТЬ: Інструмент (сам товар)
class Instrument(models.Model):
    # Зв'язок "один-до-багатьох": одна категорія може містити багато інструментів.
    # on_delete=models.CASCADE означає: якщо видалити категорію, видаляться і всі її товари.
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='instruments', verbose_name="Категорія")
    
    name = models.CharField(max_length=200, verbose_name="Назва інструменту")
    description = models.TextField(verbose_name="Опис")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна") # Гроші (10 цифр, 2 знаки після коми)
    stock = models.PositiveIntegerField(default=0, verbose_name="Кількість на складі") # Додатне число (не може бути мінус)
    
    # Поле для фото. upload_to='instruments/' означає, що фото зберігатимуться в папці instruments/
    image = models.ImageField(upload_to='instruments/', blank=True, null=True, verbose_name="Фото")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата додавання") # Автоматично ставить дату створення

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Інструмент"
        verbose_name_plural = "Інструменти"


# 3. СУТНІСТЬ: Замовлення
class Order(models.Model):
    # Словник можливих статусів замовлення
    STATUS_CHOICES = [
        ('pending', 'В обробці'),
        ('paid', 'Оплачено'),
        ('shipped', 'Відправлено'),
        ('cancelled', 'Скасовано'),
    ]
    
    # Зв'язок з користувачем (хто зробив замовлення). 
    # Використовуємо вбудовану таблицю User, щоб не писати свою.
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Покупець")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата замовлення")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Статус")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Загальна сума")

    def __str__(self):
        return f"Замовлення №{self.id} - {self.user.username}"

    class Meta:
        verbose_name = "Замовлення"
        verbose_name_plural = "Замовлення"