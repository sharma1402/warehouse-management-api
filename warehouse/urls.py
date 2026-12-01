from django.urls import path

from .views import (
    load_pallet_view,
    pallet_detail,
    unload_pallet_view,
    warehouse_map,
)

urlpatterns = [
    path("locations/", warehouse_map, name="warehouse-map"),
    path("pallets/<int:pk>/", pallet_detail, name="pallet-detail"),
    path("operations/load/", load_pallet_view, name="load-pallet"),
    path("operations/unload/", unload_pallet_view, name="unload-pallet"),
]