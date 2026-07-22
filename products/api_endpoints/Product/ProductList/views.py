from rest_framework.generics import ListAPIView, RetrieveAPIView

from products.models import Product
from products.api_endpoints.Product.ProductList.serializers import ProductListSerializer


class ProductListAPIView(ListAPIView):
    queryset = Product.objects.filter(is_active=True).select_related("brand", "category")
    serializer_class = ProductListSerializer
    permission_classes = []


class ProductRetrieveAPIView(RetrieveAPIView):
    queryset = Product.objects.filter(is_active=True).select_related("brand", "category")
    serializer_class = ProductListSerializer
    permission_classes = []
