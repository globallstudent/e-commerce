from rest_framework import serializers

from carts.models import Cart, CartItem


class CartItemAddSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ["id", "product", "quantity"]

    def validate(self, attrs):
        variant = attrs["product"]
        quantity = attrs.get("quantity", 1)
        if not variant.is_active:
            raise serializers.ValidationError("This product is not available.")
        if variant.stock < quantity:
            raise serializers.ValidationError("Not enough stock.")
        return attrs

    def create(self, validated_data):
        cart, _ = Cart.objects.get_or_create(user=self.context["request"].user)
        quantity = validated_data.get("quantity", 1)
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=validated_data["product"],
            defaults={"quantity": quantity},
        )
        if not created:
            item.quantity += quantity
            item.save(update_fields=["quantity", "updated_at"])
        return item
