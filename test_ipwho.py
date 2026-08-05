import requests

try:
    response = requests.get("https://ipwho.is/8.8.8.8", timeout=10)

    print("Status Code:", response.status_code)
    print("Response Text:")
    print(response.text)

except Exception as e:
    print("ERROR:", e)