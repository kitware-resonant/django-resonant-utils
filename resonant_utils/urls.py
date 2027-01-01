from __future__ import annotations

from typing import TYPE_CHECKING, Any

from django.urls import reverse

if TYPE_CHECKING:
    from django.http import HttpRequest


def reverse_absolute(request: HttpRequest, viewname: str, **kwargs: Any) -> str:
    """
    Return the absolute URL of a named route using the incoming request.

    Additional keyword arguments are forwarded to Django's reverse(), for example
    reverse_absolute(request, 'item-detail', kwargs={'pk': item.pk}).
    """
    return request.build_absolute_uri(reverse(viewname, **kwargs))
