from rest_framework.routers import DefaultRouter
from .views import DeviceTypeViewSet, DeviceViewSet, TelemetryViewSet

router = DefaultRouter()
router.register(r'device-types', DeviceTypeViewSet)
router.register(r'devices', DeviceViewSet)
router.register(r'telemetry', TelemetryViewSet)

urlpatterns = router.urls
