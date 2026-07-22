from rest_framework import permissions
from rest_framework.exceptions import ValidationError
from rest_framework.generics import UpdateAPIView

from common.choices import OrderStatus
from orders.models import Order
from orders.api_endpoints.OrderStatusUpdate.serializers import OrderStatusUpdateSerializer

ALLOWED_TRANSITIONS = {
    OrderStatus.PENDING: {OrderStatus.PAID, OrderStatus.CANCELLED},
    OrderStatus.PAID: {OrderStatus.PROCESSING, OrderStatus.CANCELLED},
    OrderStatus.PROCESSING: {OrderStatus.SHIPPED, OrderStatus.CANCELLED},
    OrderStatus.SHIPPED: {OrderStatus.DELIVERED},
}


class OrderStatusUpdateAPIView(UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusUpdateSerializer
    permission_classes = [permissions.IsAdminUser]

    def perform_update(self, serializer):
        current = serializer.instance.status
        new = serializer.validated_data.get("status", current)
        if new != current and new not in ALLOWED_TRANSITIONS.get(current, set()):
            raise ValidationError(f"Cannot change status from {current} to {new}.")
        serializer.save()
