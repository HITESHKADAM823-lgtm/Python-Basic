# Website Status Checker
# Install: pip install requests

import requests

url = input("Enter website URL (include https://): ")

try:
    response = requests.get(url, timeout=5)
    print("Status code:", response.status_code)
    print("Website is reachable." if response.ok else "Website returned an error.")
except requests.RequestException:
    print("Could not reach the website.")
