from django.apps import AppConfig

class DevicesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'devices'

    def ready(self):
        try:
            from . import mqtt  # ✅ correct spelling
            mqtt.start()        # ✅ call start
            print("✔ MQTT listener started")
        except Exception as e:
            print(f"✖ Failed to start MQTT listener: {e}")
