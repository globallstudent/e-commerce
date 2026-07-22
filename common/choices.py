from django.db.models import TextChoices


class OrderStatus(TextChoices):
    PENDING = "PENDING", "PENDING"
    PAID = "PAID", "PAID"
    PROCESSING = "PROCESSING", "PROCESSING"
    SHIPPED = "SHIPPED", "SHIPPED"
    DELIVERED = "DELIVERED", "DELIVERED"
    CANCELLED = "CANCELLED", "CANCELLED"
