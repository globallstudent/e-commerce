from rest_framework.generics import CreateAPIView
from rest_framework import permissions

from products.models import Category
from products.api_endpoints.Category.CategoryCreate.serializers import CategoryCreateSerializer


class CategoryCreateAPIView(CreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryCreateSerializer
    permission_classes = [permissions.IsAdminUser]
