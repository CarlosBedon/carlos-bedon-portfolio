import pytest
from django.urls import resolve
from django.urls import reverse

pytestmark = pytest.mark.django_db


def test_home_url():
    assert reverse("home") == "/"
    assert resolve("/").view_name == "home"


def test_portfolio_home_url():
    assert reverse("portfolio:home") == "/portfolio/"
    assert resolve("/portfolio/").view_name == "portfolio:home"


def test_home_uses_supabase_brand_logo(client, settings):
    settings.STOREFRONT_BRAND_LOGO_URL = (
        "https://example.supabase.co/storage/v1/object/public/media/logo.png"
    )
    response = client.get(reverse("home"))
    assert response.status_code == 200
    content = response.content.decode()
    assert "photo_url" not in content
    assert settings.STOREFRONT_BRAND_LOGO_URL in content
    assert "hero-carousel__brand" in content


def test_portfolio_home_still_works(client):
    response = client.get(reverse("portfolio:home"))
    assert response.status_code == 200
    assert b"Welcome" in response.content
