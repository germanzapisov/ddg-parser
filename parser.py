import requests
from bs4 import BeautifulSoup

url = "https://duckduckgo.com/html/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows 10; Win64; x64)"
}

params = {
    "q": "cats"
}

response = requests.get(url,
                        params=params,
                        headers=headers
                        )

soup = BeautifulSoup(response.text, 'html.parser')

links = soup.find_all('a', class_='result__a')

for link in links:
    href = link.get("href")
    print(href)


