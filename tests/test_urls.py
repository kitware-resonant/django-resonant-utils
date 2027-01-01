from __future__ import annotations

from django.test import RequestFactory, override_settings
from django.urls import NoReverseMatch, path
from django.views.generic import RedirectView
import pytest

from resonant_utils.urls import reverse_absolute

urlpatterns = [
    path("items/<int:pk>/", RedirectView.as_view(url="/"), name="item-detail"),
]


@override_settings(ROOT_URLCONF=__name__, ALLOWED_HOSTS=["example.org"])
def test_route_parameters() -> None:
    request = RequestFactory().get("/", secure=True, HTTP_HOST="example.org:8443")
    expected = "https://example.org:8443/items/3/"
    assert reverse_absolute(request, "item-detail", kwargs={"pk": 3}) == expected
    assert (
        reverse_absolute(request, "item-detail", args=[3], query={"page": 2})
        == expected + "?page=2"
    )


@override_settings(ROOT_URLCONF=__name__)
def test_missing_route() -> None:
    with pytest.raises(NoReverseMatch):
        reverse_absolute(RequestFactory().get("/"), "missing")
