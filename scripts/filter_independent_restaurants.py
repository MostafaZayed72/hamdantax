import csv
import re
from collections import Counter
from pathlib import Path

INPUT_CSV = Path(r"f:\projects\hamdantax\filtered_restaurants_south_florida.csv")
OUTPUT_ALL_CLEAN = Path(r"f:\projects\hamdantax\clean_independent_restaurants_south_florida.csv")
OUTPUT_TOP_2500 = Path(r"f:\projects\hamdantax\top_2500_priority_restaurants_for_serper.csv")

# National / multinational chains, fast food, big coffee, hotels, concessions, retail, institutional foodservice
CHAIN_KEYWORDS = [
    # Fast food & QSR chains
    "MCDONALD", "BURGER KING", "TACO BELL", "SUBWAY", "WENDY'S", "WENDYS",
    "KFC", "KENTUCKY FRIED", "POPEYES", "POPEYE'S", "CHICK-FIL-A", "CHICK FIL A", "CHICKFILA",
    "CHIPOTLE", "PANDA EXPRESS", "FIVE GUYS", "SHAKE SHACK", "CHECKERS", "RALLY'S",
    "ARBY'S", "ARBYS", "SONIC DRIVE", "DAIRY QUEEN", "CHURCH'S CHICKEN", "CHURCHS CHICKEN",
    "WINGSTOP", "RAISING CANE", "CULVER'S", "ZAXBY", "BOJANGLES", "JACK IN THE BOX",
    "CARL'S JR", "HARDEE'S", "WHITE CASTLE", "STEAK N SHAKE", "STEAK 'N SHAKE",
    "POLLO TROPICAL", "POLLO CAMPERO", "EL POLLO LOCO", "BOSTON MARKET",
    "JERSEY MIKE", "JIMMY JOHN", "FIREHOUSE SUBS", "CHARLEYS PHILLY", "CHARLEY'S PHILLY",
    "PENN STATION", "POTBELLY", "MCALISTER'S", "JASON'S DELI", "QUIZNOS", "SCHLOTZSKY",
    "MOE'S SOUTHWEST", "QDOBA", "TIJUANA FLATS", "BAJA FRESH", "DEL TACO", "TACO CABANA",
    "BURGERFI", "SMASHBURGER", "CULVERS", "FREDDY'S FROZEN", "PDQ ", "ZOE'S KITCHEN",
    "NOODLES & COMPANY", "PEI WEI", "SWEETGREEN", "CAVA ", "JUST SALAD", "PANERA BREAD", "PANERA",
    "AUNTIE ANNE", "CINNABON", "WETZEL'S PRETZEL", "GREAT AMERICAN COOKIES", "MRS FIELDS",
    "SBARRO", "NATHAN'S FAMOUS", "JOHNNY ROCKETS", "FUDDRUCKERS", "LONG JOHN SILVER",
    "CAPTAIN D'S", "GOLDEN KRUST", "JUICI PATTIES",

    # Pizza chains
    "PIZZA HUT", "DOMINO'S", "DOMINOS", "PAPA JOHN", "LITTLE CAESAR", "MARCO'S PIZZA",
    "HUNGRY HOWIE", "BLAZE PIZZA", "MOD PIZZA", "CALIFORNIA PIZZA KITCHEN", "JET'S PIZZA",
    "ANTHONY'S COAL", "PAPA MURPHY", "CHUCK E CHEESE", "CHUCK E. CHEESE", "CICIS PIZZA",

    # Coffee, donuts, ice cream, smoothies, juice chains
    "STARBUCKS", "DUNKIN", "TIM HORTONS", "PEET'S COFFEE", "CARIBOU COFFEE", "DUTCH BROS",
    "EINSTEIN BROS", "EINSTEIN & NOAH", "KRISPY KREME", "DUCK DONUTS",
    "BASKIN ROBBINS", "BASKIN-ROBBINS", "COLD STONE", "HAAGEN DAZS", "HAAGEN-DAZS",
    "BEN & JERRY", "CARVEL", "MENCHIE", "PINKBERRY", "YOGURTLAND", "SWEET FROG",
    "SMOOTHIE KING", "TROPICAL SMOOTHIE", "JAMBA JUICE", "PLAYA BOWLS", "JOE & THE JUICE",
    "ROBEX", "NEKTER", "CRUMBL", "INSOMNIA COOKIES", "NOTHING BUNDT", "KUNG FU TEA",

    # Casual & corporate dining chains
    "DENNY'S", "DENNYS", "IHOP", "INTERNATIONAL HOUSE OF PANCAKES", "WAFFLE HOUSE",
    "CRACKER BARREL", "FIRST WATCH", "BOB EVANS", "PERKINS", "KEKE'S BREAKFAST",
    "APPLEBEE", "CHILI'S", "CHILIS", "OLIVE GARDEN", "OUTBACK STEAKHOUSE", "LONGHORN STEAKHOUSE",
    "TEXAS ROADHOUSE", "RED LOBSTER", "CHEESECAKE FACTORY", "P.F. CHANG", "PF CHANG",
    "CARRABBA", "BONEFISH GRILL", "HOOTERS", "TWIN PEAKS", "BUFFALO WILD WINGS",
    "TGI FRIDAY", "RUBY TUESDAY", "RED ROBIN", "YARD HOUSE", "BJ'S RESTAURANT",
    "RUTH'S CHRIS", "MORTON'S THE STEAKHOUSE", "CAPITAL GRILLE", "FLEMING'S PRIME",
    "EDDIE V'S", "SEASON'S 52", "SEASONS 52", "BAHAMA BREEZE", "CHEDDAR'S SCRATCH",
    "BENIHANA", "GOLDEN CORRAL", "MILLER'S ALE HOUSE", "MILLERS ALE HOUSE", "DUFFY'S SPORTS",
    "FLANIGAN'S", "COOPER'S HAWK", "TRUE FOOD KITCHEN", "NORTH ITALIA", "EARLS KITCHEN",
    "FOGO DE CHAO", "TEXAS DE BRAZIL", "BUBBA GUMP", "HARD ROCK CAFE", "MARGARITAVILLE",
    "RAINFOREST CAFE", "PLANET HOLLYWOOD", "DAVE & BUSTER", "TOPGOLF", "TOP GOLF",
    "BOWLERO", "MAIN EVENT", "AMC ", "REGAL CINEMA", "CINEMARK", "IPIC ",

    # Hotels, motels, resorts
    "HAMPTON INN", "HOLIDAY INN", "RESIDENCE INN", "COURTYARD BY", "COURTYARD MARRIOTT",
    "MARRIOTT", "HILTON", "HYATT", "SHERATON", "WESTIN", "FOUR SEASONS", "RITZ-CARLTON",
    "RITZ CARLTON", "DOUBLETREE", "EMBASSY SUITES", "FAIRFIELD INN", "SPRINGHILL SUITES",
    "HOMEWOOD SUITES", "HOME2 SUITES", "COMFORT INN", "COMFORT SUITES", "QUALITY INN",
    "LA QUINTA", "RADISSON", "INTERCONTINENTAL", "CROWNE PLAZA", "BEST WESTERN",
    "WYNDHAM", "DAYS INN", "SUPER 8", "MOTEL 6", "EXTENDED STAY", "TOWNEPLACE SUITES",
    "ALOFT ", "ELEMENT BY", "TRU BY", "AC HOTEL", "KIMPTON", "LOEWS ", "FONTAINEBLEAU",
    "BREAKERS PALM BEACH", "ST. REGIS", "ST REGIS", "WALDORF ASTORIA", "FAIRMONT",
    "SONESTA", "OMNI ", "TRUMP NATIONAL", "DIPLOMAT BEACH", "FOUR POINTS BY",
    "CANDLEWOOD SUITES", "STAYBRIDGE SUITES", "RODEWAY INN", "ECONO LODGE",
    "HOTEL ", "RESORT ", " SUITES", " INN ", "MOTEL",

    # Retail, grocery, gas stations, institutional, stadium, airport, corporate catering
    "PUBLIX", "WHOLE FOODS", "WALMART", "TARGET", "COSTCO", "SAM'S CLUB", "SAMS CLUB",
    "BJ'S WHOLESALE", "TRADER JOE", "ALDI", "WINN-DIXIE", "WINN DIXIE", "FRESH MARKET",
    "7-ELEVEN", "7 ELEVEN", "WAWA", "RACETRAC", "CIRCLE K", "CHEVRON", "SHELL ", "EXXON",
    "MOBIL", "SUNOCO", "MARATHON ", "CVS", "WALGREENS", "IKEA", "BARNES & NOBLE",
    "NORDSTROM", "NEIMAN MARCUS", "SAKS FIFTH", "MACY'S",
    "SODEXO", "ARAMARK", "COMPASS GROUP", "LEVY PREMIUM", "BOSTON CULINARY",
    "DELAWARE NORTH", "HMS HOST", "HMSHOST", "VOLUME SERVICES", "SERVICE AMERICA",
    "SPORTSERVICE", "CONCESSION", "STADIUM", "ARENA", "BALLPARK", "AIRPORT",
    "CONCOURSE", "TERMINAL ", "CRUISE",
    "HOSPITAL", "MEDICAL CENTER", "HEALTHCARE", "CLINIC", "SENIOR LIVING",
    "ASSISTED LIVING", "NURSING", "RETIREMENT", "UNIVERSITY", "COLLEGE",
    "SCHOOL", "ACADEMY", "CHURCH ", "TEMPLE ", "SYNAGOGUE", "YMCA", "JCC ",
    "COUNTRY CLUB", "GOLF CLUB", "YACHT CLUB", "BEACH CLUB", "TENNIS CLUB",
    "GOLF ", "BANQUET HALL", "BALLROOM", "MAIN DINING", "DINING ROOM",
    "FOOD HALL", "EVENT VENUE", "EARLS RESTAURANT",
    "SNACK BAR", "CAFETERIA", "EMPLOYEE DINING", "BREAK ROOM", "LOUNGE AT ",
    "POOL BAR", "KIOSK", "VENDING", "CATERING KITCHEN", "COMMISSARY",
]

# Already emailed in initial test (keep out of priority batch to avoid duplicates)
ALREADY_EMAILED_PATTERNS = [
    "VERSAILLES RESTAURANT",
    "JOE'S STONE CRAB",
    "JOES STONE CRAB",
]

def normalize_name(name: str) -> str:
    s = (name or "").upper().strip()
    # Strip store numbers like #123 or - 123
    s = re.sub(r"#\s*\d+", "", s)
    s = re.sub(r"\b(INC|LLC|CORP|CORPORATION|LTD|LP|LLP|CO|THE|OF|RESTAURANT|RESTAURANTS|ENTERPRISES|GROUP|HOLDINGS|MANAGEMENT|HOSPITALITY)\b", "", s)
    s = re.sub(r"[^A-Z0-9]+", " ", s).strip()
    return s

def matches_blocklist(business_name: str, licensee_name: str, mailing_name: str) -> str | None:
    combined = f" {(business_name or '').upper()} | {(licensee_name or '').upper()} | {(mailing_name or '').upper()} "
    for kw in CHAIN_KEYWORDS:
        if kw in combined:
            return kw.strip()
    # Also exclude explicit store numbers like " #1234" or " STORE 45" (classic franchise pattern)
    b_up = (business_name or "").upper()
    if re.search(r"(#\s*\d{2,}|STORE\s*#?\s*\d+|UNIT\s*#?\s*\d+)", b_up):
        return "FRANCHISE_STORE_NUMBER"
    return None

def parse_seats(val: str) -> int:
    try:
        return int(float((val or "0").strip()))
    except ValueError:
        return 0

def main():
    with INPUT_CSV.open("r", encoding="utf-8", errors="replace", newline="") as f:
        rows = list(csv.DictReader(f))

    total = len(rows)

    # Step 1: Active licenses only (Primary Status Code == '20')
    active_rows = [r for r in rows if (r.get("Primary Status Code") or "").strip() == "20"]
    inactive_removed = total - len(active_rows)

    # Count locations per licensee & per normalized business name across active rows
    licensee_counts = Counter((r.get("Licensee Name") or "").strip().upper() for r in active_rows)
    biz_norm_counts = Counter(normalize_name(r.get("Business Name") or "") for r in active_rows)

    kept_candidates = []
    removed_reasons = Counter()

    for r in active_rows:
        bname = (r.get("Business Name") or "").strip()
        lname = (r.get("Licensee Name") or "").strip()
        mname = (r.get("Mailing Name") or "").strip()

        if not bname:
            removed_reasons["EMPTY_NAME"] += 1
            continue

        # Multi-unit corporate filter (>= 6 active licenses under same licensee or same normalized brand)
        if licensee_counts[lname.upper()] >= 6:
            removed_reasons["CORPORATE_MULTI_UNIT_LICENSEE_6+"] += 1
            continue

        bnorm = normalize_name(bname)
        if bnorm and biz_norm_counts[bnorm] >= 6:
            removed_reasons["MULTI_UNIT_CHAIN_BRAND_6+"] += 1
            continue

        # Keyword blocklist
        hit = matches_blocklist(bname, lname, mname)
        if hit:
            removed_reasons["CHAIN_HOTEL_CONCESSION_KEYWORD"] += 1
            continue

        # Check already emailed
        b_up = bname.upper()
        if any(p in b_up for p in ALREADY_EMAILED_PATTERNS):
            removed_reasons["ALREADY_EMAILED"] += 1
            continue

        kept_candidates.append(r)

    # Step 2: Deduplicate so we don't search/email the same owner/brand multiple times
    # Prefer the row with highest seats & phone number
    def row_quality_score(r):
        seats = parse_seats(r.get("Number of Seats or Rental Units", "0"))
        is_seat = 1 if (r.get("Rank Code") or "").strip() == "SEAT" else 0
        has_phone = 1 if ((r.get("Primary Phone Number") or "").strip() or (r.get("Secondary Phone Number") or "").strip()) else 0
        # Prime owner-operated independent restaurant sweet spot for Florida Sales Tax Audit Defense: 40 to 250 seats
        in_sweet_spot = 1 if (40 <= seats <= 250) else 0
        return (is_seat, in_sweet_spot, has_phone, min(seats, 250))

    kept_candidates.sort(key=row_quality_score, reverse=True)

    seen_licensees = set()
    seen_brand_county = set()
    deduped = []
    dup_removed = 0

    for r in kept_candidates:
        lname_key = normalize_name(r.get("Licensee Name") or "")
        bnorm = normalize_name(r.get("Business Name") or "")
        county = (r.get("Location County") or "").strip().upper()
        brand_key = (bnorm, county)

        if (lname_key and lname_key in seen_licensees) or (bnorm and brand_key in seen_brand_county):
            dup_removed += 1
            continue

        if lname_key:
            seen_licensees.add(lname_key)
        if bnorm:
            seen_brand_county.add(brand_key)
        deduped.append(r)

    # Build clean output fields
    out_fields = [
        "priority_rank",
        "business_name",
        "licensee_name",
        "mailing_name",
        "city",
        "county",
        "state",
        "zip_code",
        "address",
        "phone",
        "rank_code",
        "seats",
        "risk_level",
        "license_number",
        "search_query",
    ]

    def format_row(idx, r):
        bname = (r.get("Business Name") or "").strip()
        city = (r.get("Location City") or "").strip()
        county = (r.get("Location County") or "").strip()
        phone = (r.get("Primary Phone Number") or "").strip() or (r.get("Secondary Phone Number") or "").strip()
        return {
            "priority_rank": idx,
            "business_name": bname.title(),
            "licensee_name": (r.get("Licensee Name") or "").strip().title(),
            "mailing_name": (r.get("Mailing Name") or "").strip().title(),
            "city": city.title(),
            "county": county,
            "state": (r.get("Location State Code") or "FL").strip(),
            "zip_code": (r.get("Location Zip Code") or "").strip()[:5],
            "address": (r.get("Location Street Address") or "").strip().title(),
            "phone": phone,
            "rank_code": (r.get("Rank Code") or "").strip(),
            "seats": parse_seats(r.get("Number of Seats or Rental Units", "0")),
            "risk_level": (r.get("Base Risk Level") or "").strip(),
            "license_number": (r.get("License Number") or "").strip(),
            "search_query": f'"{bname}" {city} FL restaurant official website',
        }

    formatted = [format_row(i + 1, r) for i, r in enumerate(deduped)]

    with OUTPUT_ALL_CLEAN.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_fields)
        w.writeheader()
        w.writerows(formatted)

    with OUTPUT_TOP_2500.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_fields)
        w.writeheader()
        w.writerows(formatted[:2500])

    # Summary stats
    print("=" * 60)
    print(f"Original rows:                    {total:,}")
    print(f"Removed inactive/expired:        -{inactive_removed:,}")
    for k, v in removed_reasons.most_common():
        print(f"Removed ({k}): -{v:,}")
    print(f"Removed duplicate owners/brands: -{dup_removed:,}")
    print("-" * 60)
    print(f"FINAL CLEAN INDEPENDENT RESTAURANTS: {len(formatted):,}")
    print(f"TOP PRIORITY BATCH FOR FREE SERPER:  {min(2500, len(formatted)):,}")
    print("=" * 60)
    print("\nBreakdown by County (All Clean):")
    for k, v in Counter(x["county"] for x in formatted).most_common():
        print(f"  {k}: {v:,}")
    print("\nBreakdown by County (Top 2,500):")
    for k, v in Counter(x["county"] for x in formatted[:2500]).most_common():
        print(f"  {k}: {v:,}")
    print("\nBreakdown by Type (All Clean):")
    for k, v in Counter(x["rank_code"] for x in formatted).most_common():
        print(f"  {k}: {v:,}")
    print("\nSample of Top 25 Priority Restaurants:")
    for x in formatted[:25]:
        print(f"  #{x['priority_rank']:2d} | {x['business_name']} | {x['city']} ({x['county']}) | Seats: {x['seats']} | Phone: {x['phone']}")

if __name__ == "__main__":
    main()
