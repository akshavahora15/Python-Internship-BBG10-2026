import requests

url = "https://httpbin.org/headers"

headers = {
    "User-Agent": "MyStudyBot/1.0"
}

response = requests.get(url, headers=headers)
data = response.json()

print(data["headers"]["User-Agent"])
if data["headers"]["User-Agent"] == "MyStudyBot/1.0":
    print("User-Agent received our custom User-Agent.")