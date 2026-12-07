import csv
import re
from collections import Counter
from pathlib import Path

CLEAN_ALL = Path(r"f:\projects\hamdantax\clean_independent_restaurants_south_florida.csv")
VERIFIED_EMAILS = Path(r"f:\projects\hamdantax\verified_south_florida_restaurant_emails.csv")
OUTPUT_CSV = Path(r"f:\projects\hamdantax\batches\twilio_sms_phone_leads.csv")


def normalize_us_phone(raw: str) -> str:
    digits = re.sub(r"\D+", "", raw or "")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10:
        return ""
    # Reject invalid NANP area codes/exchanges (0 or 1 at start, or repeated dummy digits like 0000000000)
    if digits[0] in ("0", "1") or digits[3] in ("0", "1"):
        return ""
    if len(set(digits)) <= 2:
        return ""
    return f"+1{digits}"


def main():
    with VERIFIED_EMAILS.open("r", encoding="utf-8", newline="") as f:
        emailed_ranks = {str(r["priority_rank"]).strip() for r in csv.DictReader(f)}

    with CLEAN_ALL.open("r", encoding="utf-8", newline="") as f:
        all_rows = list(csv.DictReader(f))

    seen_phones = set()
    stats = Counter()
    cleaned = []

    for r in all_rows:
        rank = str(r.get("priority_rank") or "").strip()
        if rank in emailed_ranks:
            stats["SKIP_HAS_VERIFIED_EMAIL"] += 1
            continue

        e164 = normalize_us_phone(r.get("phone") or "")
        if not e164:
            stats["SKIP_INVALID_OR_EMPTY_PHONE"] += 1
            continue

        if e164 in seen_phones:
            stats["SKIP_DUPLICATE_PHONE"] += 1
            continue
        seen_phones.add(e164)

        cleaned.append({
            "priority_rank": rank,
            "business_name": (r.get("business_name") or "").strip(),
            "city": (r.get("city") or "").strip(),
            "county": (r.get("county") or "").strip(),
            "phone_e164": e164,
            "raw_phone": (r.get("phone") or "").strip(),
            "line_type": "UNCHECKED",
            "status": "PENDING",
            "sent_at": "",
            "error_message": "",
        })

    fields = ["priority_rank", "business_name", "city", "county", "phone_e164", "raw_phone", "line_type", "status", "sent_at", "error_message"]
    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(cleaned)

    print("Total clean independent restaurants:", len(all_rows))
    for k, v in stats.most_common():
        print(f"  {k}: {v}")
    print(f"FINAL UNIQUE VALID US PHONES (E.164): {len(cleaned)}")
    print("By County:", Counter(x["county"] for x in cleaned).most_common())
    print("Sample 10:")
    for x in cleaned[:10]:
        print(f"  {x['business_name']} ({x['city']}) -> {x['phone_e164']}")


if __name__ == "__main__":
    main()
