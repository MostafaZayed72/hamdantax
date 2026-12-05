"""
Extracts real, verified email addresses for South Florida restaurants
(Miami-Dade, Broward, Palm Beach) from their official websites.
"""
import csv
import re
import urllib.parse
import json
import concurrent.futures
from curl_cffi import requests
from bs4 import BeautifulSoup

INPUT_CSV = r'f:\projects\hamdantax\filtered_restaurants_south_florida.csv'
OUTPUT_JSON = r'f:\projects\hamdantax\enriched_leads_batch.json'

EXCLUDED_NAMES = [
    'BURGER KING', 'MCDONALD', 'SUBWAY', 'STARBUCKS', 'DUNKIN', 'PIZZA HUT',
    'DOMINO', 'WENDY', 'CHICK-FIL-A', 'POPEYES', 'TACO BELL', 'CHIPOTLE',
    'PANERA', 'PANDA EXPRESS', 'SONIC DRIVE', 'KFC', 'COFFEE SHOP', 'SNACK BAR',
    'PIZZA CONCESSION', 'CONCESSION', 'CAFETERIA', 'BAR (THE)'
]

def is_valid_local_business(name):
    if not name or len(name) < 4:
        return False
    upper = name.upper()
    return not any(ex in upper for ex in EXCLUDED_NAMES)

def search_restaurant_website(name, city):
    query = f'"{name}" {city} Florida restaurant'
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    try:
        resp = requests.get(url, headers=headers, impersonate="chrome120", timeout=6)
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", class_="result__url"):
            href = a.get("href", "")
            if "uddg=" in href:
                actual = urllib.parse.unquote(href.split("uddg=")[1].split("&")[0])
                # Skip social aggregators, delivery apps, government inspection sites
                skip_domains = [
                    "yelp.", "tripadvisor.", "facebook.", "instagram.", "mapquest.",
                    "yellowpages.", "doordash.", "ubereats.", "grubhub.", "floridafoodsafety.",
                    "floridafoodscores.", "inspectfl.", "restaurantji.", "menupix.", "opentable."
                ]
                if not any(sd in actual.lower() for sd in skip_domains):
                    return actual
    except Exception:
        pass
    return None

def extract_emails_from_page(url):
    emails = set()
    try:
        r = requests.get(url, impersonate="chrome120", timeout=6)
        raw = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", r.text)
        for e in raw:
            e = e.lower().strip()
            if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff|woff2|otf)$", e):
                if not any(bad in e for bad in [
                    "example.com", "domain.com", "sentry.io", "wixpress.com", "schema.org",
                    "wordpress.", "shopify.", "cloudflare.", "godaddy."
                ]):
                    emails.add(e)
        
        # Check contact link if homepage has no email
        if not emails:
            soup = BeautifulSoup(r.text, "html.parser")
            for a in soup.find_all("a", href=True):
                h = a["href"]
                if any(k in h.lower() for k in ["contact", "about", "reach", "location"]):
                    sub_url = urllib.parse.urljoin(url, h)
                    try:
                        cr = requests.get(sub_url, impersonate="chrome120", timeout=5)
                        c_raw = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", cr.text)
                        for e in c_raw:
                            e = e.lower().strip()
                            if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff|woff2|otf)$", e):
                                if not any(bad in e for bad in ["example.com", "domain.com", "sentry.io", "wixpress.com", "schema.org"]):
                                    emails.add(e)
                        if emails:
                            break
                    except Exception:
                        pass
    except Exception:
        pass
    return emails

def process_single_restaurant(row):
    name = row["Business Name"].strip()
    city = row["Location City"].strip()
    county = row["Location County"].strip()
    phone = row["Primary Phone Number"].strip()
    
    site = search_restaurant_website(name, city)
    if site:
        emails = extract_emails_from_page(site)
        if emails:
            selected_email = sorted(list(emails), key=lambda x: (not x.startswith("info"), not x.startswith("contact")))[0]
            return {
                "business_name": name,
                "licensee_name": row.get("Licensee Name", name),
                "city": city,
                "county": county,
                "phone": phone,
                "email": selected_email,
                "website": site
            }
    return None

def main(target_count=20):
    print(f"Reading restaurants from {INPUT_CSV}...")
    candidates = []
    with open(INPUT_CSV, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if is_valid_local_business(r["Business Name"]):
                candidates.append(r)
                if len(candidates) >= 120:
                    break

    print(f"Found {len(candidates)} candidate local restaurants. Scraping websites and emails in parallel...")
    results = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(process_single_restaurant, r): r for r in candidates}
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            if res:
                results.append(res)
                print(f"[{len(results)}/{target_count}] Found: {res['business_name']} ({res['city']}) -> {res['email']}")
                if len(results) >= target_count:
                    # Cancel pending
                    for f in futures:
                        f.cancel()
                    break

    print(f"\nCompleted! Saved {len(results)} verified leads to {OUTPUT_JSON}")
    with open(OUTPUT_JSON, "w", encoding="utf-8") as out:
        json.dump(results, out, indent=2)

if __name__ == "__main__":
    main(target_count=15)
