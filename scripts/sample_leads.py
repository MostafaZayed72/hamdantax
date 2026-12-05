import csv
import re
import urllib.parse
from curl_cffi import requests
from bs4 import BeautifulSoup

path = r'f:\projects\hamdantax\filtered_restaurants_south_florida.csv'
leads = []

with open(path, mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for r in reader:
        name = r['Business Name'].strip()
        city = r['Location City'].strip()
        county = r['Location County'].strip()
        phone = r['Primary Phone Number'].strip()
        
        # Skip generic or chain names
        if any(c in name.upper() for c in ['BURGER KING', 'MCDONALD', 'SUBWAY', 'STARBUCKS', 'PIZZA HUT', 'DOMINO', 'DUNKIN', 'WENDY', 'CHICK-FIL-A']):
            continue
        if len(name) > 3 and name.upper() not in ['COFFEE SHOP', 'SNACK BAR', 'RESTAURANT', 'CAFE']:
            leads.append({'name': name, 'city': city, 'county': county, 'phone': phone})
            if len(leads) >= 30:
                break

print(f"Sample of 30 unique local restaurants:")
for idx, l in enumerate(leads[:15]):
    print(f"{idx+1}. {l['name']} ({l['city']}, {l['county']})")
