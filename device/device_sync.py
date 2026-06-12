import json
import os
import time

from paho.mqtt import client as mqtt

import config
from lib import console, topic

def check() -> bool:
    for _ in range(int(os.getenv('SYNC_TIMEOUT'))):
        time.sleep(1)

        if config.IS_SYNCED:
            return True
    
    if not config.IS_SYNCED:
        console.print('error', 'Failed to sync with gateway within the expected time frame.', start=True)
        console.print('error', 'Please check the token and internet connection, then restart the gateway.')
        return False

def send(client: mqtt.Client):
    client.subscribe(topic.generate('GATEWAY_TO_DEVICE', config.GATEWAY_ID))
    console.print('info', f'Subscribed to topic: [cyan]{topic.generate('GATEWAY_TO_DEVICE', config.GATEWAY_ID)}[/cyan]', start=True)

    console.print('info', 'Syncing with gateway . . .', start=True)
    client.publish(topic.generate('DEVICE_TO_GATEWAY', config.GATEWAY_ID), json.dumps({
        'action': 'device_sync',
        'token': config.CURRENT_DEVICE['token'],
    }))

def receive(payload: dict):
    if payload.get('token') == config.CURRENT_DEVICE['token'] and payload.get('data').get('device'):
        config.CURRENT_DEVICE = payload.get('data').get('device')

        config.IS_SYNCED = True
        console.print('success', 'Sync with gateway completed successfully!', end=True)

        return