# E-commerce API

REST API for an e-commerce platform built with Django and Django REST Framework.

## Stack

- Python 3.13, Django 5.2, DRF
- PostgreSQL
- [uv](https://docs.astral.sh/uv/) for dependency management

## Apps

- `accounts` — custom email-based user model, JWT + session auth
- `common` — shared base model, media files, choices
- `products` — products, variants (price/stock/color/size), brands, categories
- `carts` — user cart: add/update/remove items, clear
- `orders` — checkout from cart (atomic stock handling), order lifecycle, cancel
- `payments` — (in progress)

## Setup

```bash
git clone https://github.com/globallstudent/e-commerce.git
cd e-commerce
uv sync
cp .env.example .env   # then edit DB credentials
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

## API

| Prefix | Description |
|---|---|
| `/api/accounts/` | `register/`, `token/`, `token/refresh/`, `me/`, `login/`, `logout/` |
| `/api/products/` | product CRUD, `brands/`, `categories/`, `colors/`, `sizes/`, `variants/` |
| `/api/common/` | `media/upload/` |
| `/api/cart/` | cart detail, `items/add/`, `items/<id>/update|delete/`, `clear/` |
| `/api/orders/` | my orders, `create/` (checkout), `<id>/cancel/`, `<id>/status/` (admin) |

Interactive docs: `/api/docs/` (OpenAPI schema at `/api/schema/`).

Catalog reads are public; writes require an admin user.
