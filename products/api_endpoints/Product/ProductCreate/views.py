from rest_framework.generics import CreateAPIView
from rest_framework import permissions

from products.models import Product
from products.api_endpoints.Product.ProductCreate.serializers import ProductCreateSerializer


class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer
    permission_classes = [permissions.IsAdminUser]
