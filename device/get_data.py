import json
import random

from paho.mqtt import client as mqtt

import config
from lib import console, topic

def response(client: mqtt.Client, payload: dict):
    if not config.IS_SYNCED:
        return

    data = {
        'temperature': random.randint(150, 180),
        'humidity': random.randint(150, 180),
    }

    client.publish(topic.generate('DEVICE_TO_GATEWAY', config.GATEWAY_ID), json.dumps({
        'action': 'get_data_response',
        'token': config.CURRENT_DEVICE['token'],
        'data': data,
    }))

    console.print('success', f'[SEND] Name: [cyan]{config.CURRENT_DEVICE["name"]}[/cyan] | Data: {data}')