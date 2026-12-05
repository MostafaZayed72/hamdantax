"""
Enrichment script for Florida Restaurant Leads.
Finds websites and emails for restaurants in Dade, Broward, and Palm Beach.
"""
import csv
import re
import time
import urllib.parse
from curl_cffi import requests
from bs4 import BeautifulSoup

INPUT_CSV = r'f:\projects\hamdantax\filtered_restaurants_south_florida.csv'
OUTPUT_CSV = r'f:\projects\hamdantax\enriched_restaurant_leads.csv'

# Exclude major corporate chains that don't need local CPA sales tax representation
EXCLUDED_KEYWORDS = [
    'MCDONALD', 'BURGER KING', 'SUBWAY', 'STARBUCKS', 'WENDY', 'DOMINO',
    'PIZZA HUT', 'TACO BELL', 'CHICK-FIL-A', 'DUNKIN', 'CHIPOTLE',
    'PANDA EXPRESS', 'POPEYES', 'PANERA', 'SONIC DRIVE', 'KFC'
]

def is_corporate_chain(name):
    upper = name.upper()
    return any(k in upper for k in EXCLUDED_KEYWORDS)

def extract_emails_from_html(html_text):
    if not html_text:
        return set()
    found = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', html_text)
    clean = set()
    for e in found:
        e = e.strip().lower()
        # Filter out common false positives and image files
        if re.search(r'\.(png|jpg|jpeg|gif|svg|webp|css|js|ico|woff|woff2)$', e):
            continue
        if any(bad in e for bad in ['example.com', 'sentry.io', 'domain.com', 'wixpress.com', 'schema.org']):
            continue
        clean.add(e)
    return clean

def search_website(business_name, city):
    query = f'"{business_name}" {city} Florida official website'
    url = f'https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    try:
        resp = requests.get(url, headers=headers, impersonate='chrome120', timeout=10)
        soup = BeautifulSoup(resp.text, 'html.parser')
        for a in soup.find_all('a', class_='result__url'):
            href = a.get('href', '').strip()
            if 'uddg=' in href:
                # Extract real url from duckduckgo redirect
                actual_url = urllib.parse.unquote(href.split('uddg=')[1].split('&')[0])
                # Skip social media or review portals
                if not any(portal in actual_url.lower() for portal in ['facebook.com', 'yelp.com', 'tripadvisor.com', 'instagram.com', 'yellowpages.com', 'mapquest.com']):
                    return actual_url
    except Exception as err:
        pass
    return None

def find_email_on_website(site_url):
    emails = set()
    try:
        resp = requests.get(site_url, timeout=10, impersonate='chrome120')
        emails.update(extract_emails_from_html(resp.text))
        
        # If no email on home, check /contact or /about
        if not emails:
            soup = BeautifulSoup(resp.text, 'html.parser')
            for a in soup.find_all('a', href=True):
                href = a['href']
                if any(k in href.lower() for k in ['contact', 'about', 'reach']):
                    target = urllib.parse.urljoin(site_url, href)
                    try:
                        c_resp = requests.get(target, timeout=8, impersonate='chrome120')
                        emails.update(extract_emails_from_html(c_resp.text))
                        if emails:
                            break
                    except Exception:
                        pass
    except Exception:
        pass
    return list(emails)

if __name__ == '__main__':
    print('Testing enrichment logic on sample...')
