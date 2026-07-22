from django.urls import path

from orders.api_endpoints import (
    OrderListAPIView,
    OrderRetrieveAPIView,
    OrderCreateAPIView,
    OrderCancelAPIView,
    OrderStatusUpdateAPIView,
)

urlpatterns = [
    path("", OrderListAPIView.as_view(), name="order-list"),
    path("create/", OrderCreateAPIView.as_view(), name="order-create"),
    path("<int:pk>/", OrderRetrieveAPIView.as_view(), name="order-retrieve"),
    path("<int:pk>/cancel/", OrderCancelAPIView.as_view(), name="order-cancel"),
    path("<int:pk>/status/", OrderStatusUpdateAPIView.as_view(), name="order-status-update"),
]
