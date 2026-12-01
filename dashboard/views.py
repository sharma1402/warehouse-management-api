from datetime import timedelta

from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.response import Response

from warehouse.models import Pallet, WarehouseLocation
from .models import OccupancySnapshot
from .serializers import OccupancySnapshotSerializer


class IsAdminOrAuditor(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in ["admin", "auditor"]
        )
    

@api_view(["GET"])
@permission_classes([IsAdminOrAuditor])
def dashboard_summary(request):
    storage_locations = WarehouseLocation.objects.filter(
        is_transfer_point=False
    )

    total_locations = storage_locations.count()
    occupied_count = Pallet.objects.filter(
        location__is_transfer_point=False
    ).count()
    free_count = total_locations - occupied_count

    today = timezone.localdate()
    start_date = today - timedelta(days=6)

    history = OccupancySnapshot.objects.filter(
        date__range=(start_date, today)
    ).order_by("date")

    return Response({
        "current": {
            "total_locations": total_locations,
            "occupied_count": occupied_count,
            "free_count": free_count,
        },
        "history": OccupancySnapshotSerializer(history, many=True).data,
        "history_note": (
            "Records marked is_sample=true are illustrative demo data, "
            "not actual historical measurements."
        ),
    })
