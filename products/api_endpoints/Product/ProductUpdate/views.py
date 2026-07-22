from rest_framework.generics import UpdateAPIView
from rest_framework import permissions

from products.models import Product
from products.api_endpoints.Product.ProductUpdate.serializers import ProductUpdateSerializer


class ProductUpdateAPIView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductUpdateSerializer
    permission_classes = [permissions.IsAdminUser]
