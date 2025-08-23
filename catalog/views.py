
from rest_framework import viewsets, permissions
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from .permissions import IsOwnerOrReadOnly
from accounts.permissions import IsSeller
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAdminUser]
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True).select_related('seller','category')
    serializer_class = ProductSerializer
    def get_permissions(self):
        if self.action in ['create','update','partial_update','destroy']:
            return [IsSeller()]
        return [permissions.AllowAny()]
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_authenticated and getattr(user, 'is_seller')():
            return Product.objects.filter(seller=user).select_related('seller','category')
        return qs
