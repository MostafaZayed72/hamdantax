import csv
import re
import urllib.parse
import time
from curl_cffi import requests
from bs4 import BeautifulSoup

def search_website(name, city):
    query = f"{name} {city} Florida official website"
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
        resp = requests.get(url, headers=headers, impersonate="chrome120", timeout=8)
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", class_="result__url"):
            h = a.get("href", "")
            if "uddg=" in h:
                actual = urllib.parse.unquote(h.split("uddg=")[1].split("&")[0])
                if not any(b in actual.lower() for b in ["yelp.", "tripadvisor.", "facebook.", "instagram.", "mapquest.", "yellowpages."]):
                    return actual
    except Exception:
        pass
    return None

def extract_emails(url):
    emails = set()
    try:
        resp = requests.get(url, timeout=8, impersonate="chrome120")
        raw = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", resp.text)
        for e in raw:
            e = e.lower().strip()
            if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff)$", e):
                if not any(bad in e for bad in ["example.com", "domain.com", "sentry.io", "wixpress.com", "schema.org"]):
                    emails.add(e)
    except Exception:
        pass
    return emails

test_restaurants = [
    ("AKASHI JAPANESE RESTAURANT", "SOUTH MIAMI"),
    ("RUSTY PELICAN", "KEY BISCAYNE"),
    ("CAPTAINS TAVERN", "MIAMI"),
    ("VERSAILLES RESTAURANT", "MIAMI"),
    ("FRANKIES PIZZA", "MIAMI"),
    ("FLANIGANS", "SURFSIDE")
]

found = []
for name, city in test_restaurants:
    site = search_website(name, city)
    print(f"Searching: {name} -> site: {site}")
    if site:
        em = extract_emails(site)
        print(f"  Emails: {em}")
        if em:
            found.append({"name": name, "city": city, "email": list(em)[0], "site": site})
    time.sleep(1)

print("Found total:", len(found))
