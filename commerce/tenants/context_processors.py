from typing import Any

from django.conf import settings
from django.http import HttpRequest

from commerce.tenants.models import Store


def current_store(request: HttpRequest) -> dict[str, Store | None]:
    """Expose the store resolved for this request.

    The tenant middleware sets ``request.store``. Admin, collected static
    files, and any other request that skips that middleware have no
    attribute, so templates receive ``None`` instead of an error.

    Parameters
    ----------
    request : HttpRequest
        Current request; may or may not have ``store`` set.

    Returns
    -------
    dict[str, Store | None]
        Context with key ``current_store``.
    """
    return {"current_store": getattr(request, "store", None)}


def storefront(request: HttpRequest) -> dict[str, Any]:
    """Expose storefront assets served from Supabase public storage.

    Parameters
    ----------
    request : HttpRequest
        Current request (unused; signature matches Django context processors).

    Returns
    -------
    dict[str, Any]
        Context with ``brand_logo_url`` from settings (interim branding GAP).
    """
    return {"brand_logo_url": settings.STOREFRONT_BRAND_LOGO_URL}
