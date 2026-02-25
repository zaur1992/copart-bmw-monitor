import requests
from bs4 import BeautifulSoup
import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
SEARCH_URL = os.environ["SEARCH_URL"]

KEYWORDS = [
    "Driver Assistance Professional",
    "Soft Close"
]

AUDIO_KEYWORDS = [
    "Harman",
    "Bowers"
]

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })

def check_cars():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(SEARCH_URL, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    links = soup.find_all("a", href=True)

    for link in links:
        if "/lot/" in link["href"]:
            lot_url = "https://www.copart.com" + link["href"]

            page = requests.get(lot_url, headers=headers)
            text = page.text

            if not any(str(year) in text for year in range(2020, 2024)):
                continue

            if "Front End" in text:
                continue

            if "Airbag Deployed" in text:
                continue

            if not all(k in text for k in KEYWORDS):
                continue

            if not any(a in text for a in AUDIO_KEYWORDS):
                continue

            send_telegram(f"🔥 BMW G30 tapıldı!\n{lot_url}")

if __name__ == "__main__":
    check_cars()
