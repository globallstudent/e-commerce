from rest_framework.generics import ListAPIView, RetrieveAPIView

from products.models import Color
from products.api_endpoints.Color.ColorList.serializers import ColorListSerializer


class ColorListAPIView(ListAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorListSerializer
    permission_classes = []


class ColorRetrieveAPIView(RetrieveAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorListSerializer
    permission_classes = []
