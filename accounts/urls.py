
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SellerViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
router = DefaultRouter()
router.register(r'sellers', SellerViewSet, basename='seller')
urlpatterns = [
    path('auth/jwt/create/', TokenObtainPairView.as_view(), name='jwt-obtain'),
    path('auth/jwt/refresh/', TokenRefreshView.as_view(), name='jwt-refresh'),
]
urlpatterns += router.urls
