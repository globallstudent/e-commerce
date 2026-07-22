import pytest
from rest_framework.test import APIClient

from accounts.models import User
from products.models import Brand, Category, Product


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def admin(db):
    return User.objects.create_superuser("admin@test.local", "Str0ng-Pass-2026")


@pytest.fixture
def user(db):
    return User.objects.create_user("user@test.local", "Str0ng-Pass-2026")


@pytest.fixture
def product(db):
    brand = Brand.objects.create(name="Nike", slug="nike")
    category = Category.objects.create(name="Shoes", slug="shoes")
    return Product.objects.create(
        name="Air Max", slug="air-max", description="Sneaker", brand=brand, category=category
    )


@pytest.mark.django_db
def test_product_list_public(client, product):
    response = client.get("/api/products/")
    assert response.status_code == 200
    assert response.data["count"] == 1
    assert response.data["results"][0]["brand_name"] == "Nike"


@pytest.mark.django_db
def test_product_detail_by_slug(client, product):
    response = client.get("/api/products/air-max/")
    assert response.status_code == 200
    assert response.data["name"] == "Air Max"


@pytest.mark.django_db
def test_product_filter_by_brand_slug(client, product):
    assert client.get("/api/products/?brand__slug=nike").data["count"] == 1
    assert client.get("/api/products/?brand__slug=adidas").data["count"] == 0


@pytest.mark.django_db
def test_brand_create_requires_admin(client, user):
    payload = {"name": "Adidas", "slug": "adidas"}
    assert client.post("/api/products/brands/create/", payload).status_code == 401

    client.force_authenticate(user)
    assert client.post("/api/products/brands/create/", payload).status_code == 403


@pytest.mark.django_db
def test_brand_create_as_admin(client, admin):
    client.force_authenticate(admin)
    response = client.post("/api/products/brands/create/", {"name": "Adidas", "slug": "adidas"})
    assert response.status_code == 201
    assert Brand.objects.filter(slug="adidas").exists()
