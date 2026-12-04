from builtins import print

import requests
from bs4 import BeautifulSoup

url = "https://github.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("h1").text
link = soup.find("a")["href"]

print("Title:", title)
print("Link:", link)