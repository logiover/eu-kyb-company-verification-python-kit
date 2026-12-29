import os
from logiover import RapidApiClient

key = os.environ.get("RAPIDAPI_KEY")
if not key:
    raise SystemExit("Set RAPIDAPI_KEY first (see https://logiover.com/guides/nordic-central-europe-kyb-api-comparison-2026/)")

client = RapidApiClient(api_key=key)
cz = client.call("czech-company-registry-ares-ico-vat-board-kyb-api", "/registers-status", {"ico": "00177041"})
fi = client.call("finland-company-registry-y-tunnus-eu-vat-tax-kyb-api", "/tax-registers", {"business_id": "0112038-9"})
no = client.call("norway-company-registry-brreg-org-board-kyb-api", "/company", {"org_number": "923609016"})
print("Czech clean standing:", cz.get("data", {}).get("kyb_clean_standing"))
print("Finland VAT active:", fi.get("data", {}).get("vat_registered"))
print("Norway org:", no.get("data", {}).get("name"))
