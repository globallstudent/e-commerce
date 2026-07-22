from rest_framework.generics import UpdateAPIView
from rest_framework.permissions import IsAuthenticated

from carts.models import CartItem
from carts.api_endpoints.CartItemUpdate.serializers import CartItemUpdateSerializer


class CartItemUpdateAPIView(UpdateAPIView):
    serializer_class = CartItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)
