from django.http import JsonResponse


def health_check(request):
    return JsonResponse(
        {
            "status": "ok",
            "service": "warehouse-api",
            "message": "Warehouse Management API is running.",
        }
    )