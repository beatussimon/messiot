from rest_framework import viewsets, permissions
from .models import DeviceType, Device, Telemetry
from .serializers import DeviceTypeSerializer, DeviceSerializer, TelemetrySerializer
from users.permissions import HasRolePermission  # import it
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from devices.models import Telemetry

# ---- DeviceType ----
class DeviceTypeViewSet(viewsets.ModelViewSet):
    queryset = DeviceType.objects.all()
    serializer_class = DeviceTypeSerializer
    permission_classes = [permissions.IsAuthenticated, HasRolePermission]

# ---- Device ----

class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated, HasRolePermission]

    # Set required permission per action
    action_permissions = {
        'list': 'view_device',
        'retrieve': 'view_device',
        'create': 'create_device',
        'update': 'update_device',
        'partial_update': 'update_device',
        'destroy': 'delete_device',
    }

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Device.objects.all()
        return Device.objects.filter(owner=user)

    def get_permissions(self):
        """
        Dynamically set permission_codename based on action.
        """
        for permission in self.permission_classes:
            if hasattr(permission, 'permission_codename'):
                permission.permission_codename = self.action_permissions.get(self.action)
        return [p() for p in self.permission_classes]



# ---- Telemetry ----
class TelemetryViewSet(viewsets.ModelViewSet):
    queryset = Telemetry.objects.all()
    serializer_class = TelemetrySerializer
    permission_classes = [permissions.IsAuthenticated, HasRolePermission]


    def get_queryset(self):
        # Optional: filter telemetry by devices owned by user
        user = self.request.user
        if user.is_staff:
            return Telemetry.objects.all()
        return Telemetry.objects.filter(device__owner=user)
    

from django.shortcuts import render

def dashboard(request):
    return render(request, 'devices/index.html')


@csrf_exempt
def latest_telemetry(request):
    """
    Returns the latest telemetry for all devices.
    Safe against invalid UUIDs or missing devices.
    """
    data = []
    telemetry_qs = Telemetry.objects.select_related('device').order_by('-timestamp')[:50]

    for t in telemetry_qs:
        try:
            data.append({
                'device': str(t.device.serial_number),
                'timestamp': t.timestamp.isoformat(),
                'distanceA': t.data.get('distanceA', None),
                'distanceB': t.data.get('distanceB', None),
                'count': t.data.get('count', None),
            })
        except Exception as e:
            print(f"Skipping telemetry id={t.id}: {e}")

    return JsonResponse(data, safe=False)
