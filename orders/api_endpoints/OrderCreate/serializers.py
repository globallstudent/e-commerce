from rest_framework import serializers

from orders.models import Order


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["phone_number", "address", "notes"]
        extra_kwargs = {
            "phone_number": {"required": True, "allow_null": False},
            "address": {"required": True, "allow_null": False},
        }
