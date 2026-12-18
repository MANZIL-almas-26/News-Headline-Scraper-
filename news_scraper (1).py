import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2")

with open("headlines.txt", "w", encoding="utf-8") as file:
    count = 0
    for headline in headlines:
        title = headline.get_text(strip=True)
        if title:
            count += 1
            file.write(f"{count}. {title}\n")

print("Headlines saved successfully!")
