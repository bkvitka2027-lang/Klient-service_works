# config/urls.py
from django.contrib import admin
from django.urls import path
from shop.views import health_check 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. Головна сторінка (просто слеш)
    path('', health_check, name='home'), 
    
    # 2. Сторінка для перевірки (щоб було як у методичці)
    path('health', health_check, name='health'), 
]