import csv
import re
import urllib.parse
import time
from curl_cffi import requests
from bs4 import BeautifulSoup

def find_restaurant_email(name, city):
    query = f'"{name}" {city} Florida official site'
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    main_url = None
    try:
        resp = requests.get(url, headers=headers, impersonate="chrome120", timeout=8)
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", class_="result__url"):
            h = a.get("href", "")
            if "uddg=" in h:
                actual = urllib.parse.unquote(h.split("uddg=")[1].split("&")[0])
                if not any(b in actual.lower() for b in ["yelp.", "tripadvisor.", "facebook.", "instagram.", "mapquest.", "yellowpages.", "doordash.", "ubereats.", "grubhub."]):
                    main_url = actual
                    break
    except Exception:
        pass

    if not main_url:
        return None, None

    emails = set()
    # Check main page
    try:
        r = requests.get(main_url, impersonate="chrome120", timeout=8)
        raw = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", r.text)
        for e in raw:
            e = e.lower().strip()
            if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff)$", e):
                if not any(b in e for b in ["example.com", "sentry.io", "wixpress.com", "domain.com", "schema.org"]):
                    emails.add(e)
                    
        # If no email on home, check /contact or /about
        if not emails:
            soup = BeautifulSoup(r.text, "html.parser")
            for a in soup.find_all("a", href=True):
                h = a["href"]
                if any(k in h.lower() for k in ["contact", "about", "touch", "reach"]):
                    contact_url = urllib.parse.urljoin(main_url, h)
                    try:
                        cr = requests.get(contact_url, impersonate="chrome120", timeout=6)
                        c_raw = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", cr.text)
                        for e in c_raw:
                            e = e.lower().strip()
                            if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff)$", e):
                                if not any(b in e for b in ["example.com", "sentry.io", "wixpress.com", "domain.com", "schema.org"]):
                                    emails.add(e)
                        if emails:
                            break
                    except Exception:
                        pass
    except Exception:
        pass

    return (list(emails)[0] if emails else None), main_url

if __name__ == "__main__":
    print("Testing extraction on list...")
    # Load 15 restaurants from filtered CSV
    targets = []
    with open(r'f:\projects\hamdantax\filtered_restaurants_south_florida.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            n = r['Business Name'].strip()
            c = r['Location City'].strip()
            if not any(bad in n.upper() for bad in ['BURGER KING', 'MCDONALD', 'SUBWAY', 'STARBUCKS', 'DUNKIN', 'PIZZA HUT', 'DOMINO', 'COFFEE SHOP', 'SNACK BAR']):
                if len(n) > 4:
                    targets.append((n, c, r['Location County']))
                    if len(targets) >= 15:
                        break

    enriched = []
    for name, city, county in targets:
        email, site = find_restaurant_email(name, city)
        print(f"[{county}] {name} ({city}) -> Site: {site} | Email: {email}")
        if email:
            enriched.append({"name": name, "city": city, "county": county, "email": email, "site": site})
        time.sleep(1)

    print(f"\nTotal enriched: {len(enriched)}/{len(targets)}")
