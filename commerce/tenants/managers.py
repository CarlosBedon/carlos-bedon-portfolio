from typing import Any

from django.db import models

from commerce.tenants.utils import get_current_store


def assign_active_store(instance: models.Model) -> bool:
    """Set ``instance.store`` from the request when it was left empty.

    An explicit store is kept. With no explicit store and no request
    store, saving would write an unscoped row, so this raises instead.

    Parameters
    ----------
    instance : models.Model
        Tenant-aware model instance with a ``store`` / ``store_id`` field.

    Returns
    -------
    bool
        ``True`` when ``store`` was assigned from the request context;
        ``False`` when an explicit store was already set.

    Raises
    ------
    ValueError
        If neither an explicit store nor a request store is available.
    """
    if instance.store_id is not None:
        return False
    store = get_current_store()
    if store is None:
        message = "A tenant record needs the active store."
        raise ValueError(message)
    instance.store = store
    return True


class TenantQuerySet(models.QuerySet):
    """Queryset that can limit rows to the store of the current request."""

    def for_active_store(self) -> models.QuerySet:
        """Filter to the request store, or return no rows when it is absent.

        Returns
        -------
        QuerySet
            Rows for the current store, or an empty queryset.
        """
        store = get_current_store()
        if store is None:
            return self.none()
        return self.filter(store=store)

    def bulk_create(self, objs: list[Any], **kwargs: Any) -> list[Any]:
        """Insert objects after assigning the active store when missing.

        Parameters
        ----------
        objs : list
            Model instances to create.
        **kwargs
            Forwarded to Django's ``QuerySet.bulk_create``.

        Returns
        -------
        list
            Created instances as returned by Django.
        """
        for obj in objs:
            assign_active_store(obj)
        return super().bulk_create(objs, **kwargs)


class TenantManager(models.Manager):
    """Default manager for a tenant-owned model.

    ``get_queryset()`` is already limited to the request store. Platform
    code that must see every store uses ``global_objects()`` or the
    model's ``all_objects`` manager.
    """

    def get_queryset(self) -> TenantQuerySet:
        """Return a queryset scoped to the active request store.

        Returns
        -------
        TenantQuerySet
            Store-filtered queryset (empty when no request store).
        """
        return TenantQuerySet(self.model, using=self._db).for_active_store()

    def global_objects(self) -> models.QuerySet:
        """Return every row, including rows from other stores.

        Returns
        -------
        QuerySet
            Unscoped queryset for platform-level use only.
        """
        return super().get_queryset()
