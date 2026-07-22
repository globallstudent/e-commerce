import pytest
from rest_framework.test import APIClient

from accounts.models import User


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user("user@test.local", "Str0ng-Pass-2026")


@pytest.mark.django_db
def test_register(client):
    response = client.post(
        "/api/accounts/register/",
        {"email": "new@test.local", "password": "Str0ng-Pass-2026"},
    )
    assert response.status_code == 201
    assert User.objects.filter(email="new@test.local").exists()


@pytest.mark.django_db
def test_register_weak_password_rejected(client):
    response = client.post(
        "/api/accounts/register/", {"email": "new@test.local", "password": "123"}
    )
    assert response.status_code == 400


@pytest.mark.django_db
def test_token_obtain_and_me(client, user):
    response = client.post(
        "/api/accounts/token/",
        {"email": "user@test.local", "password": "Str0ng-Pass-2026"},
    )
    assert response.status_code == 200
    token = response.data["access"]

    client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    response = client.get("/api/accounts/me/")
    assert response.status_code == 200
    assert response.data["email"] == "user@test.local"


@pytest.mark.django_db
def test_me_requires_auth(client):
    assert client.get("/api/accounts/me/").status_code == 401
