from rest_framework.generics import DestroyAPIView
from rest_framework.permissions import IsAuthenticated

from carts.models import CartItem


class CartItemDeleteAPIView(DestroyAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)
