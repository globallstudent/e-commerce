from rest_framework import serializers

from carts.models import CartItem


class CartItemUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ["id", "quantity"]

    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError("Quantity must be at least 1.")
        if self.instance and self.instance.product.stock < value:
            raise serializers.ValidationError("Not enough stock.")
        return value
