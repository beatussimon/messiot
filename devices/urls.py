from rest_framework.routers import DefaultRouter
from .views import DeviceTypeViewSet, DeviceViewSet, TelemetryViewSet
from django.urls import path, include
from . import views

router = DefaultRouter()
router.register(r'device-types', DeviceTypeViewSet)
router.register(r'devices', DeviceViewSet)
router.register(r'telemetry', TelemetryViewSet)


urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('latest/', views.latest_telemetry, name='latest_telemetry'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', include(router.urls)),
]