"""Storefront isolation contracts for shipped tenant behavior.

These tests lock current-feature gaps from the TK-00 audit:

- A soft-deleted store must not serve the public home.
- The storefront request path must not read tenant rows through
  ``all_objects`` or ``global_objects``.
- Public home context follows the request host, not a visitor's
  membership in another store.
"""

from http import HTTPStatus
from pathlib import Path

import pytest
from django.urls import reverse

from commerce.tenants.tests.factories import StoreDomainFactory
from commerce.tenants.tests.factories import StoreFactory
from commerce.tenants.tests.factories import StoreMembershipFactory
from commerce.tenants.utils import get_current_store
from commerce.users.tests.factories import UserFactory

pytestmark = pytest.mark.django_db

_REPO_ROOT = Path(__file__).resolve().parents[3]
_STOREFRONT_PYTHON_SURFACES = (
    Path("commerce/tenants/middleware.py"),
    Path("commerce/tenants/context_processors.py"),
    Path("commerce/tenants/utils.py"),
    Path("config/urls.py"),
)
_FORBIDDEN_UNSCOPED_READS = ("all_objects", "global_objects")


def test_soft_deleted_store_home_is_a_404(client, settings):
    """Return 404 on the public home after the store is soft-deleted.

    Parameters
    ----------
    client : Client
        Django test client.
    settings : SettingsWrapper
        Django settings fixture; ``ALLOWED_HOSTS`` is set to the domain.
    """
    store = StoreFactory()
    domain = StoreDomainFactory(
        store=store,
        domain="deleted-home.example.com",
        is_primary=True,
    )
    settings.ALLOWED_HOSTS = [domain.domain]
    store.soft_delete()
    store.refresh_from_db()

    response = client.get("/", HTTP_HOST=domain.domain)

    assert store.deleted_at is not None
    assert store.is_publishable is False
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert get_current_store() is None


def test_storefront_python_path_does_not_use_unscoped_managers():
    """Fail if storefront Python surfaces read tenant rows unscoped.

    ``.all_objects`` and ``global_objects()`` stay available for platform
    admin and tests. They must not appear on the public home path.
    """
    offenders: list[str] = []
    for relative in _STOREFRONT_PYTHON_SURFACES:
        source = (_REPO_ROOT / relative).read_text(encoding="utf-8")
        for token in _FORBIDDEN_UNSCOPED_READS:
            if token in source:
                offenders.append(f"{relative}: {token}")
    assert offenders == []


def test_storefront_home_succeeds_without_unscoped_tenant_reads(
    tenant_client,
    store_with_domain,
):
    """Serve the public home using only host-resolved store context.

    Parameters
    ----------
    tenant_client : Client
        Client bound to the primary host of ``store_with_domain``.
    store_with_domain : tuple
        Active store and its primary domain.
    """
    store, _domain = store_with_domain

    response = tenant_client.get(reverse("home"))

    assert response.status_code == HTTPStatus.OK
    assert response.context["current_store"] == store
    assert store.name.encode() in response.content


def test_member_of_another_store_still_sees_the_host_store(client, settings):
    """Keep public home bound to the host store, not the visitor membership.

    Parameters
    ----------
    client : Client
        Django test client.
    settings : SettingsWrapper
        Django settings fixture; ``ALLOWED_HOSTS`` includes both hosts.
    """
    store_a = StoreFactory(name="Alpha Mart")
    store_b = StoreFactory(name="Beta Bazaar")
    domain_a = StoreDomainFactory(
        store=store_a,
        domain="alpha.example.com",
        is_primary=True,
    )
    StoreDomainFactory(store=store_b, domain="beta.example.com", is_primary=True)
    member = UserFactory()
    StoreMembershipFactory(
        store=store_b,
        user=member,
        is_active=True,
    )
    settings.ALLOWED_HOSTS = [domain_a.domain, "beta.example.com"]
    client.force_login(member)

    response = client.get("/", HTTP_HOST=domain_a.domain)

    assert response.status_code == HTTPStatus.OK
    assert response.context["current_store"] == store_a
    assert b"Alpha Mart" in response.content
    assert b"Beta Bazaar" not in response.content
    assert get_current_store() is None
