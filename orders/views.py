
from rest_framework import status, viewsets, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer, CheckoutSerializer
from .permissions import IsBuyer, IsOrderOwner
class OrderViewSet(viewsets.GenericViewSet, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    serializer_class = OrderSerializer
    permission_classes = [IsBuyer]
    def get_queryset(self):
        return Order.objects.filter(buyer=self.request.user).prefetch_related('items__product')
    def get_object(self):
        obj = super().get_object()
        self.check_object_permissions(self.request, obj)
        return obj
    def check_object_permissions(self, request, obj):
        for permission in [IsOrderOwner()]:
            if not permission.has_object_permission(request, self, obj):
                self.permission_denied(request)
    @action(methods=['post'], detail=False)
    def checkout(self, request):
        ser = CheckoutSerializer(data=request.data, context={'request': request})
        ser.is_valid(raise_exception=True)
        order = ser.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
    @action(methods=['post'], detail=True)
    def pay(self, request, pk=None):
        order = self.get_object()
        if order.status != order.Status.PENDING:
            return Response({'detail': "To'lov holati yaroqsiz"}, status=400)
        order.status = order.Status.PAID
        order.save(update_fields=['status'])
        return Response(OrderSerializer(order).data)
