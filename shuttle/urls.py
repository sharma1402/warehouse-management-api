from django.urls import path
from .views import shuttle_status

urlpatterns = [
    path("shuttle/", shuttle_status, name="shuttle-status"),
]
