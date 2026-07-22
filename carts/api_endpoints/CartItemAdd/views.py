from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated

from carts.api_endpoints.CartItemAdd.serializers import CartItemAddSerializer


class CartItemAddAPIView(CreateAPIView):
    serializer_class = CartItemAddSerializer
    permission_classes = [IsAuthenticated]
