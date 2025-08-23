
from rest_framework import serializers
from .models import Order, OrderItem
from catalog.models import Product
class OrderItemInSerializer(serializers.Serializer):
    product = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)
class OrderItemOutSerializer(serializers.ModelSerializer):
    product_title = serializers.ReadOnlyField(source='product.title')
    class Meta:
        model = OrderItem
        fields = ['id','product','product_title','quantity','price']
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemOutSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ['id','status','total','items','created_at','updated_at']
        read_only_fields = ['status','total','created_at','updated_at']
class CheckoutSerializer(serializers.Serializer):
    items = OrderItemInSerializer(many=True)
    def validate_items(self, items):
        if not items:
            raise serializers.ValidationError("Bo'sh bo'lmasin")
        return items
    def create(self, validated_data):
        user = self.context['request'].user
        order = Order.objects.create(buyer=user)
        for it in validated_data['items']:
            product = Product.objects.get(pk=it['product'])
            OrderItem.objects.create(order=order, product=product, quantity=it['quantity'], price=product.price)
        order.recalc_total()
        return order
