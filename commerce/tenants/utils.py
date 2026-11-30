"""Pure helpers and the store bound to the current request.

Authorization does not belong here. Who can see or manage a store lives
in ``commerce.tenants.access``.
"""

from contextvars import ContextVar
from contextvars import Token
from typing import TYPE_CHECKING

from django.core.exceptions import ValidationError

if TYPE_CHECKING:
    from commerce.tenants.models import Store

DOMAIN_MAX_LENGTH = 253

_INVALID_DOMAIN_MESSAGE = "Enter a valid domain name."
_current_store: ContextVar[Store | None] = ContextVar("current_store", default=None)


def normalize_domain(value: str) -> str:
    """Return a bare host name suitable for ``StoreDomain.domain``.

    Strips outer spaces, lowercases, and removes one trailing dot.
    Rejects a full URL, a path, or a port. Internationalized names stay
    as Unicode; punycode is intentionally not applied.

    Parameters
    ----------
    value : str
        Raw host or domain string from admin input or the request host.

    Returns
    -------
    str
        Normalized bare host.

    Raises
    ------
    ValidationError
        If ``value`` is not a string or is not a bare host.
    """
    if not isinstance(value, str):
        raise ValidationError(_INVALID_DOMAIN_MESSAGE, code="invalid")
    candidate = value.strip().lower()
    if candidate.endswith("."):
        candidate = candidate[:-1]
    if not candidate or _is_not_a_bare_host(candidate):
        raise ValidationError(_INVALID_DOMAIN_MESSAGE, code="invalid")
    return candidate


def get_current_store() -> Store | None:
    """Return the store resolved for this request, if the middleware set one.

    Returns
    -------
    Store or None
        Active request store from the ContextVar, or ``None`` when unset.
    """
    return _current_store.get()


def set_current_store(store: Store) -> Token[Store | None]:
    """Bind ``store`` to the current request context.

    Parameters
    ----------
    store : Store
        Store resolved for this HTTP request.

    Returns
    -------
    Token[Store | None]
        Token that must be passed to ``reset_current_store``.
    """
    return _current_store.set(store)


def reset_current_store(token: Token[Store | None]) -> None:
    """Restore the context that was active before ``set_current_store``.

    Parameters
    ----------
    token : Token[Store | None]
        Value returned by ``set_current_store``.
    """
    _current_store.reset(token)


def _is_not_a_bare_host(candidate: str) -> bool:
    """Return whether ``candidate`` looks like a URL, path, or host:port.

    Parameters
    ----------
    candidate : str
        Already stripped/lowercased host candidate.

    Returns
    -------
    bool
        ``True`` when the value must be rejected as a bare host.
    """
    if "://" in candidate:
        return True
    if "/" in candidate:
        return True
    return ":" in candidate
