from uuid import UUID

from dotenv import load_dotenv

load_dotenv()

import device
import config

def main():
        config.CURRENT_DEVICE['token'] = str(UUID('ff59712052d04a4399e87ee644601fca'))
        config.GATEWAY_ID = str(UUID('1e687379f13d4c249de6a5214fd6f24c'))

        device.run()

        return

if __name__ == '__main__':
    main()