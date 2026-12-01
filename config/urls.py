
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("api/", include("warehouse.urls")),
    path("api/", include("shuttle.urls")),
    path("api/", include("dashboard.urls")),
    path("api/auth/", include("accounts.urls")),
]
