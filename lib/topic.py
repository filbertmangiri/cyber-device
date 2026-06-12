import os
from typing import Literal

TopicType = Literal['DEVICE_TO_GATEWAY', 'GATEWAY_TO_DEVICE']

def generate(type: TopicType, *args: str) -> str:
    return os.getenv('TOPIC_PREFIX') + '/' + os.getenv(f'TOPIC_{type}') + ('/' if args else '') + '/'.join(args)