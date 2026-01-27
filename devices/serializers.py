from rest_framework import serializers
from .models import DeviceType, Device, Telemetry

class DeviceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceType
        fields = ['id', 'name', 'description', 'created_at']


class DeviceSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Device
        fields = [
            'id',
            'owner',
            'owner_username',
            'device_type',
            'serial_number',
            'firmware_version',
            'is_active',
            'created_at'
        ]


class TelemetrySerializer(serializers.ModelSerializer):
    device_serial = serializers.ReadOnlyField(source='device.serial_number')

    class Meta:
        model = Telemetry
        fields = ['id', 'device', 'device_serial', 'timestamp', 'data']
