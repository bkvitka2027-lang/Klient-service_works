# shop/admin.py
from django.contrib import admin
# Імпортуємо наші моделі з файлу models.py
from .models import Category, Instrument, Order

# Реєструємо кожну модель в адмін-панелі.
# Після цього ви зможете зайти на /admin і керувати товарами через зручний інтерфейс.
admin.site.register(Category)
admin.site.register(Instrument)
admin.site.register(Order)