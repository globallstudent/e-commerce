import pytest
from rest_framework.test import APIClient

from accounts.models import User
from common.choices import OrderStatus
from orders.models import Order
from products.models import Brand, Product, ProductVariant


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user("user@test.local", "Str0ng-Pass-2026")


@pytest.fixture
def admin(db):
    return User.objects.create_superuser("admin@test.local", "Str0ng-Pass-2026")


@pytest.fixture
def variant(db):
    brand = Brand.objects.create(name="Nike", slug="nike")
    product = Product.objects.create(name="Air Max", slug="air-max", description="x", brand=brand)
    return ProductVariant.objects.create(name="Air Max 42", price=1_500_000, product=product, stock=10)


CHECKOUT = {"phone_number": "+998901234567", "address": "Tashkent"}


def fill_cart(client, variant, quantity=3):
    client.post("/api/cart/items/add/", {"product": variant.id, "quantity": quantity})


@pytest.mark.django_db
def test_checkout_creates_order_and_decrements_stock(client, user, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)

    response = client.post("/api/orders/create/", CHECKOUT)
    assert response.status_code == 201
    assert response.data["status"] == OrderStatus.PENDING
    assert response.data["total_price"] == 3 * 1_500_000

    variant.refresh_from_db()
    assert variant.stock == 7
    assert client.get("/api/cart/").data["items"] == []


@pytest.mark.django_db
def test_checkout_empty_cart_rejected(client, user):
    client.force_authenticate(user)
    assert client.post("/api/orders/create/", CHECKOUT).status_code == 400


@pytest.mark.django_db
def test_checkout_requires_address(client, user, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)
    assert client.post("/api/orders/create/", {}).status_code == 400


@pytest.mark.django_db
def test_cancel_restores_stock(client, user, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)
    order_id = client.post("/api/orders/create/", CHECKOUT).data["id"]

    response = client.post(f"/api/orders/{order_id}/cancel/")
    assert response.status_code == 200
    assert response.data["status"] == OrderStatus.CANCELLED
    variant.refresh_from_db()
    assert variant.stock == 10

    assert client.post(f"/api/orders/{order_id}/cancel/").status_code == 400


@pytest.mark.django_db
def test_orders_isolated_per_user(client, user, admin, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)
    order_id = client.post("/api/orders/create/", CHECKOUT).data["id"]

    client.force_authenticate(admin)
    assert client.get(f"/api/orders/{order_id}/").status_code == 404


@pytest.mark.django_db
def test_status_transition_validation(client, admin, user, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)
    order_id = client.post("/api/orders/create/", CHECKOUT).data["id"]

    client.force_authenticate(admin)
    # PENDING -> SHIPPED is not allowed
    assert client.patch(f"/api/orders/{order_id}/status/", {"status": "SHIPPED"}).status_code == 400
    # PENDING -> PAID -> PROCESSING -> SHIPPED -> DELIVERED
    for status in ("PAID", "PROCESSING", "SHIPPED", "DELIVERED"):
        response = client.patch(f"/api/orders/{order_id}/status/", {"status": status})
        assert response.status_code == 200, response.data

    order = Order.objects.get(pk=order_id)
    assert order.status == OrderStatus.DELIVERED


@pytest.mark.django_db
def test_status_update_requires_admin(client, user, variant):
    client.force_authenticate(user)
    fill_cart(client, variant)
    order_id = client.post("/api/orders/create/", CHECKOUT).data["id"]
    assert client.patch(f"/api/orders/{order_id}/status/", {"status": "PAID"}).status_code == 403
