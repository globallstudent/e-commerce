import pytest
from rest_framework.test import APIClient

from accounts.models import User
from products.models import Brand, Product, ProductVariant


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user("user@test.local", "Str0ng-Pass-2026")


@pytest.fixture
def variant(db):
    brand = Brand.objects.create(name="Nike", slug="nike")
    product = Product.objects.create(name="Air Max", slug="air-max", description="x", brand=brand)
    return ProductVariant.objects.create(name="Air Max 42", price=1_500_000, product=product, stock=5)


@pytest.mark.django_db
def test_cart_requires_auth(client):
    assert client.get("/api/cart/").status_code == 401


@pytest.mark.django_db
def test_add_and_merge_items(client, user, variant):
    client.force_authenticate(user)
    assert client.post("/api/cart/items/add/", {"product": variant.id, "quantity": 2}).status_code == 201
    assert client.post("/api/cart/items/add/", {"product": variant.id, "quantity": 1}).status_code == 201

    response = client.get("/api/cart/")
    assert len(response.data["items"]) == 1
    assert response.data["items"][0]["quantity"] == 3
    assert response.data["total"] == 3 * 1_500_000


@pytest.mark.django_db
def test_add_over_stock_rejected(client, user, variant):
    client.force_authenticate(user)
    response = client.post("/api/cart/items/add/", {"product": variant.id, "quantity": 99})
    assert response.status_code == 400


@pytest.mark.django_db
def test_clear_cart(client, user, variant):
    client.force_authenticate(user)
    client.post("/api/cart/items/add/", {"product": variant.id, "quantity": 1})
    client.delete("/api/cart/clear/")
    assert client.get("/api/cart/").data["items"] == []
