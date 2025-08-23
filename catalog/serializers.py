
from rest_framework import serializers
from .models import Category, Product
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name']
class ProductSerializer(serializers.ModelSerializer):
    seller = serializers.ReadOnlyField(source='seller.username')
    class Meta:
        model = Product
        fields = ['id','seller','category','title','description','price','is_active','created_at','updated_at']
        read_only_fields = ['id','seller','created_at','updated_at']
