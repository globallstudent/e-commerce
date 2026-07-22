from django.db import transaction
from rest_framework.exceptions import ValidationError
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from common.choices import OrderStatus
from orders.models import Order
from products.models import ProductVariant
from orders.api_endpoints.OrderList.serializers import OrderSerializer


class OrderCancelAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        with transaction.atomic():
            order = get_object_or_404(
                Order.objects.select_for_update(), pk=pk, user=request.user
            )
            if order.status != OrderStatus.PENDING:
                raise ValidationError("Only pending orders can be cancelled.")

            variants = {
                v.id: v
                for v in ProductVariant.objects.select_for_update().filter(
                    order_items__order=order
                )
            }
            for item in order.items.all():
                variants[item.product_id].stock += item.quantity
            ProductVariant.objects.bulk_update(variants.values(), ["stock"])

            order.status = OrderStatus.CANCELLED
            order.save(update_fields=["status", "updated_at"])

        return Response(OrderSerializer(order).data)
