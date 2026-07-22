from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated

from carts.models import Cart
from carts.api_endpoints.CartDetail.serializers import CartSerializer


class CartDetailAPIView(RetrieveAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        cart, _ = Cart.objects.prefetch_related("items__product").get_or_create(
            user=self.request.user
        )
        return cart
