# shop/views.py
from django.http import JsonResponse, HttpResponse
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import exception_handler

from .models import Category, Instrument, Order
from .serializers import CategorySerializer, InstrumentSerializer, OrderSerializer


def health_check(request):
    """
    Головна сторінка з меню посилань на API.
    """
    html = """
    <!DOCTYPE html>
    <html lang="uk">
    <head>
        <meta charset="UTF-8">
        <title>Muzhubit API</title>
        <style>
            body { font-family: Arial, sans-serif; background: #1e1e1e; color: #f0f0f0; text-align: center; padding-top: 80px; }
            h1 { color: #4CAF50; }
            .menu { margin-top: 40px; }
            .menu a {
                display: inline-block; margin: 10px; padding: 15px 30px;
                background: #333; color: #fff; text-decoration: none;
                border-radius: 8px; transition: 0.3s;
            }
            .menu a:hover { background: #4CAF50; }
            .status { color: #4CAF50; font-weight: bold; margin-top: 30px; }
        </style>
    </head>
    <body>
        <h1>🎸 Muzhubit API</h1>
        <p>Ласкаво просимо до системи управління музичним магазином.</p>
        <div class="menu">
            <a href="/api/categories/">📂 Категорії</a>
            <a href="/api/instruments/">🎸 Інструменти</a>
            <a href="/api/orders/">🛒 Замовлення</a>
            <a href="/admin/">⚙️ Адмінка</a>
        </div>
        <p class="status">Статус сервера: Healthy ✅</p>
    </body>
    </html>
    """
    return HttpResponse(html)


def json_health_check(request):
    """
    Технічний JSON health-check (залишаємо для методички).
    """
    return JsonResponse({
        "status": "Healthy",
        "project": "Muzhubit API",
        "message": "Все працює!"
    }, json_dumps_params={'ensure_ascii': False})


# Обробник помилок за RFC 7807 (Problem Details)
def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        response.data = {
            "type": "about:blank",
            "title": "Помилка валідації" if response.status_code == 400 else "Помилка",
            "status": response.status_code,
            "detail": response.data
        }
    return response


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('id')
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['id', 'name']


class InstrumentViewSet(viewsets.ModelViewSet):
    queryset = Instrument.objects.select_related('category').all().order_by('id')
    serializer_class = InstrumentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['id', 'name', 'price', 'created_at']

    def get_queryset(self):
        qs = super().get_queryset()
        category_id = self.request.query_params.get('category')
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')

        if category_id:
            qs = qs.filter(category_id=category_id)
        if min_price:
            qs = qs.filter(price__gte=min_price)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        return qs

    @action(detail=True, methods=['get'])
    def in_stock(self, request, pk=None):
        instrument = self.get_object()
        return Response({"in_stock": instrument.stock > 0, "stock": instrument.stock})


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related('user').all().order_by('-created_at')
    serializer_class = OrderSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['created_at', 'total_price', 'status']

    def get_queryset(self):
        qs = super().get_queryset()
        status_filter = self.request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)
        return qs