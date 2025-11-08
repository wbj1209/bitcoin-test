import requests

url = "https://api.alternative.me/fng/"
response = requests.get(url)
data = response.json()

print("📊 공포탐욕지수:", data["data"][0]["value"])
print("😨 상태:", data["data"][0]["value_classification"])
