from django.urls import path

from carts.api_endpoints import (
    CartDetailAPIView,
    CartItemAddAPIView,
    CartItemUpdateAPIView,
    CartItemDeleteAPIView,
    CartClearAPIView,
)

urlpatterns = [
    path("", CartDetailAPIView.as_view(), name="cart-detail"),
    path("items/add/", CartItemAddAPIView.as_view(), name="cart-item-add"),
    path("items/<int:pk>/update/", CartItemUpdateAPIView.as_view(), name="cart-item-update"),
    path("items/<int:pk>/delete/", CartItemDeleteAPIView.as_view(), name="cart-item-delete"),
    path("clear/", CartClearAPIView.as_view(), name="cart-clear"),
]
