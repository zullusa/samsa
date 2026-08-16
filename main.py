import json
import uuid
import os

import requests
from dotenv import load_dotenv

from classes.auth import auth

load_dotenv()

MODEM_NAME = os.getenv('MODEM_NAME', 'UsbQmi0')
MODEM_USER = os.getenv('MODEM_USER', 'samsa')
MODEM_PASSWORD = os.getenv('MODEM_PASSWORD', 'samsa')
MODEM_URL_BASE = os.getenv('MODEM_URL_BASE', 'http://192.168.0.1')
DEST_NUMBER = os.getenv('DEST_NUMBER', '+79000000000')
URL_AUTH = f'{MODEM_URL_BASE}/auth'
URL_RCI = f'{MODEM_URL_BASE}/rci/'




if __name__ == '__main__':
    number = DEST_NUMBER
    message = uuid.uuid4().__str__()
    headers = auth(URL_AUTH, MODEM_USER, MODEM_PASSWORD)
    rci_payload = [{"sms":{"send":{"interface": MODEM_NAME,"to":number,"message":message}}}]
    r = requests.post(URL_RCI, data=json.dumps(rci_payload), headers=headers)
    if r.status_code == 200:
        print(r.json())
    elif r.status_code == 401:
        headers = auth(URL_AUTH, MODEM_USER, MODEM_PASSWORD)
    else:
        print(r.json())


