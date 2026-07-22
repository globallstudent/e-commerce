from django.db import models

from common.models import BaseModel


class Cart(BaseModel):
    user = models.OneToOneField(
        "accounts.User", on_delete=models.CASCADE, related_name="cart"
    )

    def __str__(self):
        return f"Cart({self.user})"


class CartItem(BaseModel):
    cart = models.ForeignKey(
        "carts.Cart", on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(
        "products.ProductVariant", on_delete=models.CASCADE, related_name="cart_items"
    )
    quantity = models.PositiveIntegerField(default=1)

    class Meta(BaseModel.Meta):
        constraints = [
            models.UniqueConstraint(fields=["cart", "product"], name="unique_cart_item")
        ]

    def __str__(self):
        return f"CartItem({self.cart_id}, {self.product_id})"
