import json
import os

from paho.mqtt import client as mqtt

from device import device_sync, get_data
from lib import console

def run():
    console.clear()
    console.print('info', 'Starting device . . . [red](Press Ctrl+C to stop)[/red]')
    console.print('info', 'Connecting to MQTT broker . . .', start=True)
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(os.getenv('BROKER_HOST'), int(os.getenv('BROKER_PORT')))
    client.loop_start()

    try:
        if not device_sync.check():
            raise KeyboardInterrupt()

        while True:
            pass
    except KeyboardInterrupt:
        console.print('info', 'Stopping device . . .', start=True)
    finally:
        client.loop_stop()
        client.disconnect()

def on_connect(client: mqtt.Client, userdata, flags: mqtt.ConnectFlags, reason_code: mqtt.ReasonCode, properties: mqtt.Properties):
    if reason_code != 0:
        console.print('error', f'Failed to connect to MQTT broker. Return code: {reason_code}')
        return
    
    console.print('success', 'Connected to MQTT broker successfully!')

    device_sync.send(client)

def on_message(client: mqtt.Client, userdata, message: mqtt.MQTTMessage):
    try:
        payload = json.loads(message.payload.decode())

        if not isinstance(payload, dict):
            raise ValueError()
    except (json.JSONDecodeError, ValueError):
        console.print('unexpected', 'Recieved invalid JSON. Topic: ' + f'[cyan]{message.topic}[/cyan]')
        return
    
    match payload.get('action'):
        case 'device_sync_response':
            device_sync.receive(payload)
        case 'get_data':
            get_data.response(client, payload)
        case _:
            return