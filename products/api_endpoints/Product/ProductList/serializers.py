from rest_framework import serializers

from products.models import Product


class ProductListSerializer(serializers.ModelSerializer):
    brand_name = serializers.SerializerMethodField()
    category_name = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "brand",
            "brand_name",
            "category",
            "category_name",
            "is_active",
            "created_at",
            "updated_at",
        ]

    def get_brand_name(self, obj):
        if obj.brand:
            return obj.brand.name
        return None

    def get_category_name(self, obj):
        if obj.category:
            return obj.category.name
        return None
