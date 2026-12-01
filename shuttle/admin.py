
from django.contrib import admin
from .models import Shuttle


@admin.register(Shuttle)
class ShuttleAdmin(admin.ModelAdmin):
    list_display = ("shuttle_id", "status", "battery_level", "updated_at")
    list_filter = ("status",)
    search_fields = ("shuttle_id",)
