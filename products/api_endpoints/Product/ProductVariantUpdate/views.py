from rest_framework.generics import UpdateAPIView
from rest_framework import permissions

from products.models import ProductVariant
from products.api_endpoints.Product.ProductVariantUpdate.serializers import ProductVariantUpdateSerializer


class ProductVariantUpdateAPIView(UpdateAPIView):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantUpdateSerializer
    permission_classes = [permissions.IsAdminUser]
    lookup_field = 'pk'
