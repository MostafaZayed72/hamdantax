import base64
import csv
import json
import os
import urllib.parse
import urllib.request

SID = os.environ.get("TWILIO_ACCOUNT_SID", "").strip()
TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "").strip()
AUTH = base64.b64encode(f"{SID}:{TOKEN}".encode()).decode()


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Authorization": f"Basic {AUTH}"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))


def main():
    bal = get_json(f"https://api.twilio.com/2010-04-01/Accounts/{SID}/Balance.json")
    print("Twilio Balance:", bal.get("balance"), bal.get("currency"))

    # Check Toll-Free verification status via Messaging API
    try:
        tf = get_json("https://messaging.twilio.com/v1/Tollfree/Verifications?PageSize=5")
        for v in tf.get("verifications") or []:
            print("Toll-Free Verification:", v.get("tollfree_phone_number_sid"), "Status:", v.get("status"))
    except Exception as e:
        print("Toll-Free check note:", e)

    with open(r"f:\projects\hamdantax\batches\twilio_sms_phone_leads.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))[:5]

    for r in rows:
        num = r["phone_e164"]
        data = get_json(
            f"https://lookups.twilio.com/v2/PhoneNumbers/{urllib.parse.quote(num)}?Fields=line_type_intelligence"
        )
        lti = data.get("line_type_intelligence") or {}
        print(f"  {r['business_name']} | {num} -> type={lti.get('type')} | carrier={lti.get('carrier_name')}")


if __name__ == "__main__":
    main()
