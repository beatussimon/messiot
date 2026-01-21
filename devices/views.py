from rest_framework import viewsets, permissions
from .models import DeviceType, Device, Telemetry
from .serializers import DeviceTypeSerializer, DeviceSerializer, TelemetrySerializer

# ---- DeviceType ----
class DeviceTypeViewSet(viewsets.ModelViewSet):
    queryset = DeviceType.objects.all()
    serializer_class = DeviceTypeSerializer
    permission_classes = [permissions.IsAuthenticated]


# ---- Device ----
class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Optional: users see only their own devices unless staff
        user = self.request.user
        if user.is_staff:
            return Device.objects.all()
        return Device.objects.filter(owner=user)


# ---- Telemetry ----
class TelemetryViewSet(viewsets.ModelViewSet):
    queryset = Telemetry.objects.all()
    serializer_class = TelemetrySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Optional: filter telemetry by devices owned by user
        user = self.request.user
        if user.is_staff:
            return Telemetry.objects.all()
        return Telemetry.objects.filter(device__owner=user)
