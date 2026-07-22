from rest_framework.generics import DestroyAPIView
from rest_framework import permissions

from products.models import Category


class CategoryDeleteAPIView(DestroyAPIView):
    queryset = Category.objects.all()
    permission_classes = [permissions.IsAdminUser]
