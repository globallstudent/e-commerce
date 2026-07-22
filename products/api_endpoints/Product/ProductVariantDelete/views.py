from rest_framework.generics import DestroyAPIView
from rest_framework import permissions

from products.models import ProductVariant


class ProductVariantDeleteAPIView(DestroyAPIView):
    queryset = ProductVariant.objects.all()
    permission_classes = [permissions.IsAdminUser]
    lookup_field = 'pk'
