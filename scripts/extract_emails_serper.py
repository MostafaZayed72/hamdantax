import concurrent.futures
import csv
import html as html_lib
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

INPUT_CSV = Path(r"f:\projects\hamdantax\top_2500_priority_restaurants_for_serper.csv")
OUTPUT_CSV = Path(r"f:\projects\hamdantax\extracted_restaurant_emails.csv")
PROGRESS_JSONL = Path(r"f:\projects\hamdantax\serper_extraction_progress.jsonl")

SERPER_API_KEY = os.environ.get("SERPER_API_KEY", "").strip()
SERPER_URL = "https://google.serper.dev/search"

# Skip directory / aggregator / delivery / review / news / messenger domains when picking the restaurant's official website
AGGREGATOR_DOMAINS = {
    "yelp.com", "tripadvisor.com", "facebook.com", "fb.com", "fb.me", "m.me",
    "instagram.com", "twitter.com", "x.com", "tiktok.com", "youtube.com", "linkedin.com",
    "wa.me", "whatsapp.com", "linktr.ee", "bit.ly", "tinyurl.com", "goo.gl", "g.page",
    "mapquest.com", "yellowpages.com", "superpages.com", "whitepages.com",
    "doordash.com", "ubereats.com", "grubhub.com", "postmates.com", "seamless.com",
    "delivery.com", "eatstreet.com", "waitr.com", "caviar.com", "ezcater.com",
    "opentable.com", "resy.com", "exploretock.com", "tock.com", "toasttab.com", "clover.com",
    "slice.com", "slicelife.com", "menupages.com", "allmenus.com", "menufy.com", "spotmenus.com",
    "gloriafood.com", "beyondmenu.com", "order.online", "chownow.com", "popmenu.com",
    "singleplatform.com", "chefi.biz", "restaurantji.com", "restaurantguru.com", "zmenu.com",
    "sirved.com", "zomato.com", "restaurant.com", "menuwithprice.com", "usarestaurants.info",
    "floridarestaurants.com", "findmeglutenfree.com", "happycow.net", "thefork.com",
    "foursquare.com", "nextdoor.com", "google.com", "bing.com", "apple.com",
    "wikipedia.org", "reddit.com", "pinterest.com", "quora.com", "medium.com",
    "bbb.org", "dnb.com", "manta.com", "bizapedia.com", "sunbiz.org", "opencorporates.com",
    "city-data.com", "myfloridalicense.com", "flhealthcharts.gov", "zoominfo.com", "rocketreach.co",
    "wheree.com", "wanderlog.com", "timeout.com", "eater.com", "miaminewtimes.com",
    "palmbeachpost.com", "miamiherald.com", "sun-sentinel.com", "local10.com", "nbcmiami.com",
    "cbsnews.com", "wsvn.com", "usatoday.com", "tcpalm.com", "naplesnews.com",
    "infatuation.com", "theinfatuation.com", "thrillist.com", "zagat.com", "groupon.com",
    "chamberofcommerce.com", "alignable.com", "local.yahoo.com", "yellowbot.com",
    "merchantcircle.com", "brownbook.net", "cylex.us.com", "hotfrog.com", "dexknows.com",
    "citysearch.com", "trip.com", "expedia.com", "booking.com", "hotels.com", "airbnb.com",
    "eventbrite.com", "visitflorida.com", "visitlauderdale.com", "miamiandbeaches.com",
    "thepalmbeaches.com", "discoverthepalmbeaches.com", "clematisstreet.org",
    "lasolasboulevard.com", "catering.com", "angi.com", "thumbtack.com",
}

BAD_URL_SUBSTRINGS = (
    "/restaurant-inspections/",
    "/directory/",
    "/business-directory/",
    "/listing/",
    "/listings/",
    "/places/",
    "/restaurants/fl/",
)

BAD_EMAIL_DOMAINS = {
    "example.com", "domain.com", "email.com", "yoursite.com", "yourdomain.com",
    "sentry.io", "sentry.wixpress.com", "wixpress.com", "wix.com", "squarespace.com",
    "wordpress.com", "wordpress.org", "godaddy.com", "cloudflare.com", "google.com",
    "gstatic.com", "googleapis.com", "schema.org", "w3.org", "facebook.com",
    "instagram.com", "twitter.com", "tiktok.com", "yelp.com", "opentable.com",
    "toasttab.com", "doordash.com", "ubereats.com", "grubhub.com", "bento.box",
    "getbento.com", "popmenu.com", "spoton.com", "squareup.com", "shopify.com",
    "mailchimp.com", "constantcontact.com", "hubspot.com", "zendesk.com",
    "gravatar.com", "fontawesome.com", "jsdelivr.net", "unpkg.com", "jquery.com",
}

BAD_EMAIL_PREFIXES = (
    "noreply", "no-reply", "donotreply", "do-not-reply", "mailer-daemon",
    "postmaster", "webmaster", "hostmaster", "abuse", "privacy", "dmca",
    "accessibility", "copyright", "legal", "careers", "jobs", "hr@", "recruiting",
)

EMAIL_REGEX = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,10}\b")
IMG_EXT_REGEX = re.compile(r"\.(png|jpg|jpeg|gif|svg|webp|ico|css|js|woff|woff2|ttf|pdf|mp4)$", re.I)

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


def get_base_domain(url: str) -> str:
    try:
        host = urllib.parse.urlparse(url).netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        return host.split(":")[0]
    except Exception:
        return ""


def is_aggregator(url: str) -> bool:
    host = get_base_domain(url)
    if not host:
        return True
    low_url = url.lower()
    if any(sub in low_url for sub in BAD_URL_SUBSTRINGS):
        return True
    for agg in AGGREGATOR_DOMAINS:
        if host == agg or host.endswith("." + agg):
            return True
    return False


def serper_search(query: str, api_key: str) -> dict:
    payload = json.dumps({"q": query, "gl": "us", "hl": "en", "num": 8}).encode("utf-8")
    req = urllib.request.Request(
        SERPER_URL,
        data=payload,
        headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def decode_cfemail(hex_str: str) -> str:
    try:
        r = int(hex_str[:2], 16)
        return "".join(chr(int(hex_str[i:i + 2], 16) ^ r) for i in range(2, len(hex_str), 2))
    except Exception:
        return ""


def extract_emails_from_html_blob(blob: str) -> set[str]:
    found = set()
    if not blob:
        return found
    # Decode Cloudflare obfuscated emails
    for cf in re.findall(r'data-cfemail=["\']([0-9a-fA-F]+)["\']', blob):
        dec = decode_cfemail(cf)
        if "@" in dec:
            found.add(dec)
    unescaped = html_lib.unescape(blob)
    for m in re.findall(r"mailto:([^\"'?\s>]+)", unescaped, re.I):
        found.add(urllib.parse.unquote(m))
    found.update(EMAIL_REGEX.findall(unescaped))
    return found


def fetch_html(url: str, timeout: int = 8) -> str:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "text" not in ctype and "html" not in ctype and "xml" not in ctype and ctype != "":
                return ""
            return resp.read(350_000).decode("utf-8", errors="replace")
    except Exception:
        return ""


def clean_emails(raw_emails: set[str], site_domain: str) -> list[str]:
    valid = []
    seen = set()
    for em in raw_emails:
        em = em.strip().lower().strip(".,;:<>\"'()")
        if em in seen or len(em) > 80 or ".." in em:
            continue
        if IMG_EXT_REGEX.search(em):
            continue
        if "@" not in em:
            continue
        local, dom = em.split("@", 1)
        if not local or not dom or "." not in dom:
            continue
        if any(dom == bad or dom.endswith("." + bad) for bad in BAD_EMAIL_DOMAINS):
            continue
        if any(local.startswith(p) for p in BAD_EMAIL_PREFIXES):
            continue
        seen.add(em)
        valid.append(em)

    # Prioritize emails matching the restaurant's own domain, then info/contact/events/gm/owner, then gmail/etc.
    def score(em: str):
        local, dom = em.split("@", 1)
        same_dom = 1 if (site_domain and (dom == site_domain or dom.endswith("." + site_domain))) else 0
        good_role = 1 if local in {"info", "contact", "hello", "events", "reservations", "manager", "gm", "owner", "admin", "office", "catering"} else 0
        is_gmail = 1 if dom in {"gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com", "aol.com"} else 0
        return (same_dom, good_role, is_gmail, -len(em))

    valid.sort(key=score, reverse=True)
    return valid


def extract_emails_from_site(site_url: str) -> list[str]:
    parsed = urllib.parse.urlparse(site_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"
    site_domain = get_base_domain(site_url)
    found = set()

    pages_to_check = [site_url]
    html = fetch_html(site_url)
    if html:
        found.update(extract_emails_from_html_blob(html))

        # Discover contact/about/catering links on same domain
        links = re.findall(r'href=["\']([^"\']+)["\']', html, re.I)
        extra = []
        for lnk in links:
            low = lnk.lower()
            if any(k in low for k in ("contact", "about", "catering", "event", "private-dining", "connect")):
                full = urllib.parse.urljoin(origin, lnk)
                if get_base_domain(full) == site_domain and full not in pages_to_check and full not in extra:
                    extra.append(full)
        pages_to_check.extend(extra[:3])

    # Fallback common contact paths if still empty
    if not clean_emails(found, site_domain):
        for suffix in ("/contact", "/contact-us", "/about", "/private-events"):
            cand = origin + suffix
            if cand not in pages_to_check:
                pages_to_check.append(cand)

    for url in pages_to_check[1:5]:
        sub_html = fetch_html(url, timeout=6)
        if not sub_html:
            continue
        found.update(extract_emails_from_html_blob(sub_html))
        if clean_emails(found, site_domain):
            break

    return clean_emails(found, site_domain)


def process_row(row: dict, api_key: str) -> dict:
    bname = row["business_name"]
    city = row["city"]
    query = f'{bname} {city} FL restaurant'
    result = {
        "priority_rank": row["priority_rank"],
        "business_name": bname,
        "licensee_name": row["licensee_name"],
        "city": city,
        "county": row["county"],
        "phone": row["phone"],
        "seats": row["seats"],
        "website": "",
        "email": "",
        "all_emails": "",
        "status": "NO_WEBSITE",
    }

    try:
        data = serper_search(query, api_key)
    except Exception as e:
        result["status"] = f"SERPER_ERROR:{type(e).__name__}"
        return result

    # Also scan snippets in case email appears directly in search results
    snippet_emails = set()
    candidate_urls = []
    seen_domains = set()

    # Check knowledgeGraph website first
    kg = data.get("knowledgeGraph") or {}
    if kg.get("website") and not is_aggregator(kg["website"]):
        dom = get_base_domain(kg["website"])
        if dom not in seen_domains:
            seen_domains.add(dom)
            candidate_urls.append(kg["website"])

    # Check organic results (collect up to 2 distinct non-aggregator official sites)
    for item in data.get("organic") or []:
        snip = f"{item.get('title', '')} {item.get('snippet', '')}"
        snippet_emails.update(EMAIL_REGEX.findall(snip))
        link = item.get("link") or ""
        if link and not is_aggregator(link):
            dom = get_base_domain(link)
            if dom not in seen_domains and len(candidate_urls) < 2:
                seen_domains.add(dom)
                candidate_urls.append(link)

    emails = []
    used_url = candidate_urls[0] if candidate_urls else ""
    for cand_url in candidate_urls:
        found = extract_emails_from_site(cand_url)
        if found:
            used_url = cand_url
            emails = found
            break

    if used_url:
        result["website"] = used_url

    if not emails and snippet_emails:
        emails = clean_emails(snippet_emails, get_base_domain(used_url))

    if emails:
        result["email"] = emails[0]
        result["all_emails"] = "; ".join(emails[:3])
        result["status"] = "FOUND"
    elif used_url:
        result["status"] = "WEBSITE_NO_EMAIL"

    return result


def main():
    api_key = SERPER_API_KEY or (sys.argv[1].strip() if len(sys.argv) > 1 else "")
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 2450
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 12

    if not api_key:
        print("ERROR: Missing SERPER_API_KEY. Usage: python extract_emails_serper.py <API_KEY> [limit] [workers]")
        sys.exit(1)

    with INPUT_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))[:limit]

    # Resume support: load already processed priority_ranks
    done_map = {}
    if PROGRESS_JSONL.exists():
        with PROGRESS_JSONL.open("r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    rec = json.loads(line)
                    done_map[str(rec["priority_rank"])] = rec

    pending = [r for r in rows if str(r["priority_rank"]) not in done_map]
    print(f"Total target: {len(rows)} | Already done: {len(done_map)} | Remaining: {len(pending)} | Workers: {workers}")

    start_ts = time.time()
    found_count = sum(1 for v in done_map.values() if v.get("email"))

    if pending:
        with PROGRESS_JSONL.open("a", encoding="utf-8") as pf:
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
                futures = {ex.submit(process_row, r, api_key): r for r in pending}
                processed = 0
                for fut in concurrent.futures.as_completed(futures):
                    res = fut.result()
                    done_map[str(res["priority_rank"])] = res
                    pf.write(json.dumps(res, ensure_ascii=False) + "\n")
                    pf.flush()
                    processed += 1
                    if res.get("email"):
                        found_count += 1
                    if processed % 50 == 0 or processed == len(pending):
                        elapsed = time.time() - start_ts
                        print(f"[{processed}/{len(pending)}] Total Emails Found: {found_count} | Elapsed: {elapsed:.1f}s")

    # Deduplicate final emails and export clean CSV
    seen_emails = set()
    final_rows = []
    for r in rows:
        rec = done_map.get(str(r["priority_rank"]))
        if not rec or not rec.get("email"):
            continue
        em = rec["email"].lower().strip()
        if em in seen_emails:
            continue
        seen_emails.add(em)
        final_rows.append(rec)

    fields = ["priority_rank", "business_name", "licensee_name", "city", "county", "phone", "seats", "website", "email", "all_emails", "status"]
    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(final_rows)

    print("=" * 60)
    print(f"DONE! Total unique verified-format emails extracted: {len(final_rows)}")
    print(f"Saved to: {OUTPUT_CSV}")
    print("=" * 60)


if __name__ == "__main__":
    main()
