from rest_framework.generics import DestroyAPIView
from rest_framework import permissions

from products.models import Product


class ProductDeleteAPIView(DestroyAPIView):
    queryset = Product.objects.all()
    permission_classes = [permissions.IsAdminUser]
