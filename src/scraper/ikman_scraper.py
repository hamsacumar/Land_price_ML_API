import requests
from bs4 import BeautifulSoup
import re


class IkmanScraper:

    def scrape(self):

        url = "https://ikman.lk/en/ads/sri-lanka/land"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        listings = []

        ads = soup.select("a[href*='/en/ad/']")

        seen = set()

        for ad in ads:

            text = ad.get_text(strip=True)

            if not text:
                continue

            if len(text) < 15:
                continue

            if text in seen:
                continue
            seen.add(text)

            bad_words = ["login", "chat", "post", "all ads", "categories"]

            if any(b in text.lower() for b in bad_words):
                continue

            # 🔥 IMPORTANT FIX (THIS WAS MISSING)
            parsed = parse_listing(text)

            # skip invalid parsed data
            if parsed["price"] is None and parsed["size"] is None:
                continue

            listings.append(parsed)

        return listings

def parse_listing(text):

    # size
    size = None
    size_match = re.search(r"(\d+(\.\d+)?)\s*perch", text)
    if size_match:
        size = float(size_match.group(1))

    # price per perch
    price = None
    price_match = re.search(r"Rs\s*([\d,]+)", text)
    if price_match:
        price = int(price_match.group(1).replace(",", ""))

    # district guess (simple rule)
    districts = ["Colombo", "Gampaha", "Kalutara", "Kandy", "Matara", "Kurunegala"]
    district = next((d for d in districts if d in text), None)

    return {
        "title": text,
        "size": size,
        "price": price,
        "district": district,
        "city": None,
        "road_access": None,
        "source": "ikman"
    }