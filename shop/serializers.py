# shop/serializers.py
from rest_framework import serializers
from .models import Category, Instrument, Order


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Назва категорії має містити мінімум 2 символи.")
        return value


class InstrumentSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Instrument
        fields = [
            'id', 'category', 'category_name', 'name', 'description',
            'price', 'stock', 'image', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Ціна має бути більшою за 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Кількість на складі не може бути від'ємною.")
        return value


class OrderSerializer(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Order
        fields = ['id', 'user', 'user_name', 'created_at', 'status', 'total_price']
        read_only_fields = ['id', 'created_at']

    def validate_total_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Загальна сума не може бути від'ємною.")
        return value