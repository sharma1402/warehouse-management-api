
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Shuttle
from .serializers import ShuttleSerializer


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def shuttle_status(request):
    shuttle = Shuttle.objects.first()

    if shuttle is None:
        return Response(
            {"detail": "No shuttle has been configured."},
            status=404,
        )

    return Response(ShuttleSerializer(shuttle).data)
