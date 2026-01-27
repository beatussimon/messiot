from django.core.management.base import BaseCommand
from devices.models import Device

class Command(BaseCommand):
    help = 'List all registered devices'

    def handle(self, *args, **options):
        devices = Device.objects.all()
        if not devices.exists():
            self.stdout.write(self.style.WARNING('No devices found. Create one in Django Admin first.'))
            return
        
        self.stdout.write(self.style.SUCCESS('=== Registered Devices ==='))
        for device in devices:
            status = '✓ Active' if device.is_active else '✗ Inactive'
            self.stdout.write(f"\nDevice: {device.device_type}")
            self.stdout.write(f"  UUID: {device.serial_number}")
            self.stdout.write(f"  Owner: {device.owner.username}")
            self.stdout.write(f"  Status: {status}")
            self.stdout.write(f"  Created: {device.created_at}")
