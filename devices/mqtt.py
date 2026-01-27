import threading
import paho.mqtt.client as mqtt
import json
import time
from django.core.exceptions import ValidationError
from .models import Device, Telemetry

# ===== UNIQUE BROKER CONFIG =====
BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "messiot/devices/+/telemetry"
USERNAME = None
PASSWORD = None

def on_connect(client, userdata, flags, rc):
    """Called when client connects to broker"""
    if rc == 0:
        print(f"✓ MQTT Connected to {BROKER}:{PORT}")
        client.subscribe(TOPIC)
        print(f"✓ MQTT subscribed to: {TOPIC}")
    else:
        print(f"✖ MQTT Connection failed with code {rc}")

def on_disconnect(client, userdata, rc):
    """Called when client disconnects from broker"""
    if rc != 0:
        print(f"✖ MQTT Unexpected disconnection (code {rc}), reconnecting...")
        time.sleep(5)
        client.reconnect()

def on_message(client, userdata, msg):
    """Called when message is received"""
    print("\n" + "="*60)
    print("RAW topic:", msg.topic)
    print("RAW payload:", msg.payload)
    try:
        payload = json.loads(msg.payload.decode())
        parts = msg.topic.split("/")
        
        if len(parts) < 4:
            print(f"✖ Invalid topic format: {msg.topic}")
            print("   Expected: messiot/devices/{device_id}/telemetry")
            return
        
        device_id_raw = parts[2]
        print(f"✓ Device ID parsed (raw): {device_id_raw}")
        print(f"✓ Payload decoded: {payload}")

        # Handle UUID format - try exact match first, then with/without hyphens
        try:
            device = Device.objects.get(serial_number=device_id_raw)
        except Device.DoesNotExist:
            # If no exact match, try adding/removing hyphens
            if len(device_id_raw) == 32 and '-' not in device_id_raw:
                # Add hyphens: 32 chars → 36 chars with dashes
                device_id_formatted = f"{device_id_raw[0:8]}-{device_id_raw[8:12]}-{device_id_raw[12:16]}-{device_id_raw[16:20]}-{device_id_raw[20:32]}"
                print(f"  Trying format with hyphens: {device_id_formatted}")
                device = Device.objects.get(serial_number=device_id_formatted)
            elif len(device_id_raw) == 36 and '-' in device_id_raw:
                # Remove hyphens: 36 chars with dashes → 32 chars
                device_id_formatted = device_id_raw.replace('-', '')
                print(f"  Trying format without hyphens: {device_id_formatted}")
                device = Device.objects.get(serial_number=device_id_formatted)
            else:
                raise

        print(f"✓ Device found: {device}")
        Telemetry.objects.create(device=device, data=payload)
        print(f"✔ Telemetry saved successfully for {device}")

    except Device.DoesNotExist:
        print(f"✖ Device '{device_id_raw}' NOT found in database (tried with/without hyphens)")
        available = list(Device.objects.values_list('serial_number', flat=True))
        print(f"   Available devices: {available if available else 'NONE'}")
    except ValidationError as ve:
        print(f"✖ Validation error: {ve}")
    except Exception as e:
        print(f"✖ MQTT error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("="*60 + "\n")


def start_mqtt():
    """Main MQTT listener thread"""
    client = mqtt.Client(client_id=f"messiot-django-{int(time.time())}", protocol=mqtt.MQTTv311)
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    
    # Prevent issues with queued messages
    try:
        client.max_queued_messages_set(0)
    except:
        pass  # Method may not exist in older versions
    
    if USERNAME and PASSWORD:
        client.username_pw_set(USERNAME, PASSWORD)
    
    try:
        print(f"✓ Connecting to MQTT broker: {BROKER}:{PORT}")
        client.connect(BROKER, PORT, keepalive=60)
        print(f"✓ Starting MQTT event loop...")
        client.loop_forever()
    except Exception as e:
        print(f"✖ MQTT connection error: {e}")
        import traceback
        traceback.print_exc()

def start():
    """Start MQTT listener in background thread"""
    thread = threading.Thread(target=start_mqtt, daemon=True)
    thread.name = "MQTT-Listener"
    thread.start()
    print("✓ MQTT listener thread started")
