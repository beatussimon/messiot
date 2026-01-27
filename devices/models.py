from django.db import models
from django.conf import settings
import uuid

class DeviceType(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Device(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='devices'
    )
    device_type = models.ForeignKey(DeviceType, on_delete=models.SET_NULL, null=True)
    serial_number = models.CharField(max_length=255, unique=True, editable=True, help_text="Device identifier (UUID or string)")
    firmware_version = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device_type} - {self.serial_number}"

class Telemetry(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='telemetry')
    timestamp = models.DateTimeField(auto_now_add=True)
    data = models.JSONField()  # flexible for multiple sensor types

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.device} @ {self.timestamp}"
