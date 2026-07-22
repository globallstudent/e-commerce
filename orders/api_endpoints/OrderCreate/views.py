from django.db import transaction
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from carts.models import CartItem
from orders.models import Order, OrderItem
from products.models import ProductVariant
from orders.api_endpoints.OrderCreate.serializers import OrderCreateSerializer
from orders.api_endpoints.OrderList.serializers import OrderSerializer


class OrderCreateAPIView(CreateAPIView):
    serializer_class = OrderCreateSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart_items = CartItem.objects.filter(cart__user=request.user)
        if not cart_items.exists():
            raise ValidationError("Cart is empty.")

        with transaction.atomic():
            items = list(cart_items.select_related("product"))
            variant_ids = [item.product_id for item in items]
            variants = {
                v.id: v
                for v in ProductVariant.objects.select_for_update().filter(id__in=variant_ids)
            }

            for item in items:
                variant = variants[item.product_id]
                if not variant.is_active:
                    raise ValidationError(f"'{variant}' is no longer available.")
                if variant.stock < item.quantity:
                    raise ValidationError(f"Not enough stock for '{variant}'.")

            total = sum(variants[item.product_id].price * item.quantity for item in items)
            order = Order.objects.create(
                user=request.user, total_price=total, **serializer.validated_data
            )

            order_items = []
            for item in items:
                variant = variants[item.product_id]
                order_items.append(
                    OrderItem(
                        order=order,
                        product=variant,
                        quantity=item.quantity,
                        price=variant.price,
                    )
                )
                variant.stock -= item.quantity
            OrderItem.objects.bulk_create(order_items)
            ProductVariant.objects.bulk_update(variants.values(), ["stock"])
            cart_items.delete()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
