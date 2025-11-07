from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST


def health(request):
    return JsonResponse({"status": "ok"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include('dashboard.urls')),
    path("", include('users.urls')),
    path("", include('trading.urls')),
    path("health/", health),
    path("metrics/", include('django_prometheus.urls')),
]
