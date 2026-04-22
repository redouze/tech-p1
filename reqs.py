import requests
from collections import defaultdict
import time

urls = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/404",
    "https://httpbin.org/status/500",
    "https://httpbin.org/delay/2",
]

MAX_RETRIES = 3
TIMEOUT = 1

stats = defaultdict(int)

for url in urls:
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            print(f"Запит до {url}, спроба {attempt}")

            response = requests.get(url, timeout=TIMEOUT)

            stats[response.status_code] += 1

            if response.status_code < 500:
                break

        except requests.exceptions.Timeout:
            print("Timeout!")
            stats["timeout"] += 1

        except requests.exceptions.RequestException as e:
            print(f"Інша помилка: {e}")
            stats["error"] += 1

        time.sleep(0.5)

total_requests = sum(stats.values())
success = sum(
    count
    for code, count in stats.items()
    if isinstance(code, int) and 200 <= code < 300
)
client_errors = sum(
    count
    for code, count in stats.items()
    if isinstance(code, int) and 400 <= code < 500
)
server_errors = sum(
    count
    for code, count in stats.items()
    if isinstance(code, int) and 500 <= code < 600
)
timeouts = stats.get("timeout", 0)

print("\n----- ЗВІТ -----")
print(f"Всього запитів (з усіма спробами): {total_requests}")
print(f"Успішних (2xx): {success}")
print(f"Клієнтські помилки (4xx): {client_errors}")
print(f"Серверні помилки (5xx): {server_errors}")
print(f"Timeout: {timeouts}")
print("\nДетальна статистика:")
print(dict(stats))
