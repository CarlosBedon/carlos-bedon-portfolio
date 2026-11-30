from django.conf import settings


def current_store(request):
    """Expose the store resolved for this request.

    The tenant middleware sets ``request.store``. Admin, collected static
    files, and any other request that skips that middleware have no
    attribute, so templates receive ``None`` instead of an error.
    """
    return {"current_store": getattr(request, "store", None)}


def storefront(request):
    """Expose storefront assets served from Supabase public storage."""
    return {"brand_logo_url": settings.STOREFRONT_BRAND_LOGO_URL}
