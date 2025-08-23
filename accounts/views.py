
from rest_framework import mixins, viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import UserOutSerializer, SellerCreateSerializer
from .permissions import IsAdmin, IsSuperAdmin
User = get_user_model()
class SellerViewSet(viewsets.GenericViewSet, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    queryset = User.objects.filter(role=User.Roles.SELLER)
    serializer_class = UserOutSerializer
    permission_classes = [IsAdmin]
    @action(detail=False, methods=['post'], permission_classes=[IsAdmin])
    def create_seller(self, request):
        ser = SellerCreateSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        user = ser.save()
        return Response(UserOutSerializer(user).data, status=status.HTTP_201_CREATED)
    @action(detail=True, methods=['delete'], permission_classes=[IsSuperAdmin])
    def delete(self, request, pk=None):
        self.get_object().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
