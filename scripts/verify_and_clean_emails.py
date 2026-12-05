import concurrent.futures
import csv
import json
import re
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

INPUT_CSV = Path(r"f:\projects\hamdantax\extracted_restaurant_emails.csv")
OUTPUT_VERIFIED_CSV = Path(r"f:\projects\hamdantax\verified_south_florida_restaurant_emails.csv")
BATCH_DIR = Path(r"f:\projects\hamdantax\batches")

# Extra third-party / SaaS / directory / template / chain domains to drop
DROP_DOMAINS = {
    "chefi.biz", "wix.com", "wixpress.com", "sentry.io", "squarespace.com",
    "godaddy.com", "secureserver.net", "weebly.com", "shopify.com", "toasttab.com",
    "opentable.com", "resy.com", "doordash.com", "ubereats.com", "grubhub.com",
    "yelp.com", "tripadvisor.com", "facebook.com", "instagram.com", "google.com",
    "apple.com", "microsoft.com", "cloudflare.com", "amazonaws.com", "stripe.com",
    "paypal.com", "square.com", "squareup.com", "clover.com", "spoton.com",
    "popmenu.com", "getbento.com", "bentobox.com", "chownow.com", "menufy.com",
    "slicelife.com", "olo.com", "sevenrooms.com", "tripleseat.com", "cvent.com",
    "mailchimp.com", "constantcontact.com", "hubspot.com", "salesforce.com",
    "zendesk.com", "intercom.io", "freshdesk.com", "typeform.com", "jotform.com",
    "wordpress.org", "wordpress.com", "elementor.com", "yoast.com", "automattic.com",
    "themegrill.com", "envato.com", "themeforest.net", "mysite.com", "example.com",
    "domain.com", "email.com", "test.com", "placeholder.com", "company.com",
    "flemingssteakhouse.com", "bloominbrands.com", "darden.com", "brinker.com",
    "landrysinc.com", "ruthschris.com", "mortons.com", "benihana.com",
    "cheesecakefactory.com", "pfchangs.com", "outback.com", "carrabbas.com",
    "bonefishgrill.com", "longhornsteakhouse.com", "olivegarden.com",
    "marriott.com", "hilton.com", "hyatt.com", "ihg.com", "wyndham.com",
    "accor.com", "fourseasons.com", "ritzcarlton.com", "loewshotels.com",
    "kimptonhotels.com", "aimbridge.com", "sodexo.com", "aramark.com",
    "compass-usa.com", "levyrestaurants.com", "delawarenorth.com",
    "miamiherald.com", "palmbeachpost.com", "sun-sentinel.com", "timeout.com",
    "eater.com", "miaminewtimes.com", "theinfatuation.com", "thrillist.com",
    "compass.com", "feverup.com", "coralspringsflnews.com", "livinginpembrokepines.org",
    "apex.aero", "greatlocations.com", "eventbrite.com", "zillow.com", "realtor.com",
    "redfin.com", "loopnet.com", "tripadvisor.com", "patch.com", "local10.com",
    "nbcmiami.com", "wsvn.com", "sunbiz.org", "yelp.com", "groupon.com",
    "whatnow.com", "waze.com", "hauteliving.com", "miamibeachvisitorcenter.com",
    "secretmiami.com", "themiamiguide.com", "oceandrive.com", "bocamag.com",
    "palmbeachillustrated.com", "fortlauderdalemagazine.com", "miamilivingmagazine.com",
    "newtimesbroward.com", "browardpalmbeach.com", "flamingomag.com", "thrillist.com",
    "fodors.com", "frommers.com", "lonelyplanet.com", "michelin.com", "viator.com",
    "checkpleasefl.com", "faena.com", "trumpmiami.com",
}

DROP_LOCAL_PREFIXES = (
    "noreply", "no-reply", "donotreply", "do-not-reply", "mailer-daemon",
    "postmaster", "webmaster", "hostmaster", "abuse", "privacy", "dmca",
    "accessibility", "copyright", "legal", "careers", "jobs", "recruiting",
    "recruitment", "press", "media", "pr@", "advertising", "ads@", "support@",
    "help@", "security", "compliance", "unsubscribe", "bounce", "spam",
    "editor@", "editorial@", "news@", "tips@", "newsroom", "weddings@", "wedding@",
    "bizdev@", "partnerships@", "syndication", "licensing",
    "test@", "example", "yourname", "youremail", "name@", "user@", "email@",
    "sample@", "placeholder", "filler@", "john.doe", "jane.doe", "first.last",
)

ALREADY_EMAILED = {
    "info@versaillesrestaurant.com",
    "info@joesstonecrab.com",
}

STRICT_EMAIL_RE = re.compile(r"^[a-z0-9][a-z0-9._%+-]{0,62}@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z]{2,10})+$")
HEX_HASH_LOCAL_RE = re.compile(r"^[a-f0-9]{16,}$")


def check_mx(domain: str) -> tuple[str, bool, str]:
    url = f"https://dns.google/resolve?name={urllib.parse.quote(domain)}&type=MX"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/dns-json"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        if data.get("Status") != 0:
            return domain, False, f"DNS_STATUS_{data.get('Status')}"
        answers = data.get("Answer") or []
        mx_hosts = []
        for ans in answers:
            if ans.get("type") == 15:  # MX
                val = (ans.get("data") or "").strip()
                # RFC 7505 null MX ("0 .") means domain accepts no mail
                if val in ("0 .", "0."):
                    return domain, False, "NULL_MX"
                mx_hosts.append(val)
        if mx_hosts:
            return domain, True, mx_hosts[0]
        return domain, False, "NO_MX"
    except Exception as e:
        return domain, False, f"ERR:{type(e).__name__}"


def is_clean_email(em: str) -> tuple[bool, str]:
    em = (em or "").strip().lower()
    if em in ALREADY_EMAILED:
        return False, "ALREADY_EMAILED"
    if not STRICT_EMAIL_RE.match(em):
        return False, "BAD_FORMAT"
    if ".." in em or em.startswith("."):
        return False, "BAD_DOTS"
    local, dom = em.split("@", 1)
    if HEX_HASH_LOCAL_RE.match(local):
        return False, "HEX_HASH"
    # Filter iCal / event calendar UIDs like 10002296-1797530400-1797539400@domain.com
    if sum(c.isdigit() for c in local) >= 10 or re.match(r"^\d{5,}-", local):
        return False, "CALENDAR_OR_NUMERIC_ID"
    # Filter hotel / resort / news / visitor-center / magazine domains in email
    if any(tok in dom for tok in ("hotel", "resort", "news", "magazine", "herald", "tribune", "gazette", "realty", "realtor", "realestate", "airlines", "visitorcenter", "visitflorida", "tourism", ".gov", ".edu")):
        return False, "NON_RESTAURANT_DOMAIN"
    if any(dom == d or dom.endswith("." + d) for d in DROP_DOMAINS):
        return False, "DROP_DOMAIN"
    for pref in DROP_LOCAL_PREFIXES:
        if pref.endswith("@"):
            if local + "@" == pref:
                return False, "DROP_PREFIX"
        elif local.startswith(pref):
            return False, "DROP_PREFIX"
    # Filter obvious encoded garbage like u003einfo@... or 20info@...
    if local.startswith("u00") or local.startswith("x20") or local.startswith("20"):
        if re.match(r"^(u00[0-9a-f]{2}|x20|20[a-z])", local):
            return False, "ENCODED_PREFIX"
    return True, "OK"


def main():
    with INPUT_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    print(f"Loaded {len(rows)} extracted rows.")

    # Step 1: Syntax & hygiene filter
    hygiene_passed = []
    drop_reasons = Counter()
    domain_counts = Counter()

    for r in rows:
        em = (r.get("email") or "").strip().lower()
        ok, reason = is_clean_email(em)
        if not ok:
            drop_reasons[reason] += 1
            continue
        r["email"] = em
        dom = em.split("@", 1)[1]
        domain_counts[dom] += 1
        hygiene_passed.append(r)

    print("\nTop 20 email domains in hygiene-passed list:")
    for d, c in domain_counts.most_common(20):
        print(f"  {c:4d} | {d}")

    # Detect suspicious non-consumer domains appearing >= 4 times (e.g. a web design agency / POS / template company)
    CONSUMER_DOMAINS = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com", "icloud.com", "live.com", "bellsouth.net", "comcast.net", "att.net", "me.com", "msn.com"}
    suspicious_multi = {d for d, c in domain_counts.items() if c >= 4 and d not in CONSUMER_DOMAINS}
    if suspicious_multi:
        print(f"\nDropping suspicious multi-restaurant non-consumer domains (>=4): {suspicious_multi}")
        filtered_stage2 = []
        for r in hygiene_passed:
            dom = r["email"].split("@", 1)[1]
            if dom in suspicious_multi:
                drop_reasons["SUSPICIOUS_AGENCY_OR_CHAIN_DOMAIN"] += 1
            else:
                filtered_stage2.append(r)
        hygiene_passed = filtered_stage2

    # Step 2: Live DNS MX verification across all unique domains in parallel
    unique_domains = sorted({r["email"].split("@", 1)[1] for r in hygiene_passed})
    print(f"\nRunning live DNS MX check on {len(unique_domains)} unique domains...")

    mx_results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=25) as ex:
        for dom, valid, detail in ex.map(check_mx, unique_domains):
            mx_results[dom] = (valid, detail)

    verified = []
    for r in hygiene_passed:
        dom = r["email"].split("@", 1)[1]
        valid, detail = mx_results.get(dom, (False, "UNKNOWN"))
        if not valid:
            drop_reasons[f"MX_FAIL:{detail}"] += 1
            continue
        r["mx_record"] = detail
        # Clean business name title & ensure non-empty
        verified.append(r)

    # Sort best quality first: custom domain email matching website first, then gmail/etc., then by priority_rank
    def quality_key(r):
        em = r["email"]
        dom = em.split("@", 1)[1]
        site = (r.get("website") or "").lower()
        matches_site = 1 if dom in site else 0
        is_custom = 1 if dom not in CONSUMER_DOMAINS else 0
        return (-matches_site, -is_custom, int(r["priority_rank"]))

    verified.sort(key=quality_key)

    # Write master verified CSV
    fields = ["priority_rank", "business_name", "licensee_name", "city", "county", "phone", "seats", "website", "email", "mx_record"]
    with OUTPUT_VERIFIED_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(verified)

    # Create safe Warm-Up batches for Resend domain warm-up
    BATCH_DIR.mkdir(exist_ok=True)
    batches = [
        ("day_1_batch_40.csv", verified[0:40]),
        ("day_2_batch_50.csv", verified[40:90]),
        ("day_3_batch_75.csv", verified[90:165]),
        ("day_4_batch_100.csv", verified[165:265]),
        ("day_5_batch_150.csv", verified[265:415]),
        ("remaining_verified_emails.csv", verified[415:]),
    ]
    for fname, subset in batches:
        with (BATCH_DIR / fname).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(subset)

    print("\n" + "=" * 60)
    print(f"Input extracted emails:            {len(rows)}")
    for k, v in drop_reasons.most_common():
        print(f"Dropped ({k}): -{v}")
    print("-" * 60)
    print(f"FINAL MX-VERIFIED CLEAN EMAILS:    {len(verified)}")
    print("=" * 60)
    print("\nBreakdown by County (Verified):")
    for k, v in Counter(r["county"] for r in verified).most_common():
        print(f"  {k}: {v}")
    print("\nWarm-up Batches Created:")
    for fname, subset in batches:
        print(f"  {fname}: {len(subset)} emails")
    print("\nSample of Top 20 MX-Verified Restaurant Emails:")
    for i, r in enumerate(verified[:20], 1):
        print(f"  {i:2d}. {r['business_name']} ({r['city']}) -> {r['email']}")


if __name__ == "__main__":
    main()
