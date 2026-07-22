from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.response import Response

from products.models import ProductVariant
from products.api_endpoints.Product.ProductVariantList.serializers import ProductVariantListSerializer


class ProductVariantListAPIView(ListAPIView):
    queryset = ProductVariant.objects.select_related("product", "color", "size")
    serializer_class = ProductVariantListSerializer
    permission_classes = []
    filterset_fields = ["product", "color", "size", "is_active"]
    ordering_fields = ["price", "created_at"]


class ProductVariantRetrieveAPIView(RetrieveAPIView):
    queryset = ProductVariant.objects.select_related("product", "color", "size")
    serializer_class = ProductVariantListSerializer
    permission_classes = []
