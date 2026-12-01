from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.decorators import (
    api_view,
    permission_classes,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsAdminOrTechnician

from .models import Pallet, WarehouseLocation
from .serializers import (
    LoadPalletSerializer,
    PalletSerializer,
    UnloadPalletSerializer,
    WarehouseLocationSerializer,
)
from .services import load_pallet, unload_pallet



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def warehouse_map(request):
    locations = WarehouseLocation.objects.prefetch_related("pallet").all()
    serializer = WarehouseLocationSerializer(locations, many=True)

    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def pallet_detail(request, pk):
    pallet = get_object_or_404(Pallet, pk=pk)
    return Response(PalletSerializer(pallet).data)


@api_view(["POST"])
@permission_classes([IsAuthenticated, IsAdminOrTechnician])
def load_pallet_view(request):
    serializer = LoadPalletSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    try:
        pallet = load_pallet(**serializer.validated_data)

    except WarehouseLocation.DoesNotExist:
        return Response(
            {"error": "Destination location does not exist."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    except ValidationError as exc:
        return Response(
            {"error": exc.messages},
            status=status.HTTP_400_BAD_REQUEST,
        )

    except IntegrityError:
        return Response(
            {"error": "The pallet or destination conflicts with existing data."},
            status=status.HTTP_409_CONFLICT,
        )

    return Response(
        {
            "message": "Pallet loaded successfully.",
            "pallet": PalletSerializer(pallet).data,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated, IsAdminOrTechnician])
def unload_pallet_view(request):
    serializer = UnloadPalletSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    try:
        pallet_number = unload_pallet(
            location_code=serializer.validated_data["location_code"]
        )

    except WarehouseLocation.DoesNotExist:
        return Response(
            {"error": "Location does not exist."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    except ValidationError as exc:
        return Response(
            {"error": exc.messages},
            status=status.HTTP_400_BAD_REQUEST,
        )

    return Response(
        {
            "message": "Pallet unloaded successfully.",
            "pallet_number": pallet_number,
        },
        status=status.HTTP_200_OK,
    )