"""Root URL configuration for CompSciTrail."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("", include("apps.public_site.urls")),
    path("curriculum/", include("apps.curriculum.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("web-admin/", include("apps.web_admin.urls")),
]
