# config/urls.py
from django.contrib import admin
from django.urls import path, include
from shop.views import health_check, json_health_check

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', health_check, name='home'),
    path('health', json_health_check, name='health'),
    path('', include('shop.urls')),
]