import requests
import time
import sys

if len(sys.argv) < 2:
    print("Usage: python client.py <user_id> [interval_seconds]")
    sys.exit(1)

user_id = sys.argv[1]
interval = int(sys.argv[2]) if len(sys.argv) > 2 else 30
api_url = "http://localhost:8000"

while True:
    try:
        response = requests.post(f'{api_url}/api/user/{user_id}/ping')
        if response.status_code == 200:
            print(f'[{time.strftime("%H:%M:%S")}] ✓ Пинг отправлен для {user_id}')
        else:
            print(f'[{time.strftime("%H:%M:%S")}] ✗ Ошибка: {response.status_code}')
    except Exception as e:
        print(f'[{time.strftime("%H:%M:%S")}] ✗ Ошибка подключения: {e}')
    time.sleep(interval)
