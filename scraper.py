import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = soup.find_all("h2")

    with open("headlines.txt", "w", encoding="utf-8") as file:
        for headline in headlines:
            title = headline.get_text(strip=True)

            if title:
                print(title)
                file.write(title + "\n")

    print("Headlines saved successfully!")

except requests.exceptions.RequestException as e:
    print("Website connection error:", e)

except Exception as e:
    print("Error:", e)
