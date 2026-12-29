"""One-off IGA retry: same Apify actor as scrapers/scraper_iga.py but with a
keyword query (the empty-keyword run returned 0 items on 2026-12-15).

Usage: python run_logs/iga_retry.py boeuf
Writes meat items to data/aubaines.db via scripts.db_saver (same as --db).
"""
import json, os, sys, time, urllib.request
from datetime import datetime

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, REPO)
os.chdir(REPO)

from scripts.db_saver import save_products_to_db, save_deals_json
from scrapers.scraper_iga import APIFY_KEY, is_meat, normalize, api_get

KEYWORDS = sys.argv[1] if len(sys.argv) > 1 else "boeuf"


def run_voila(max_items=100):
    payload = {
        "keywords": KEYWORDS, "location": "J7Z 1J6", "maxItems": max_items,
        "scrapeProductDetails": False,
        "proxyConfiguration": {"useApifyProxy": True, "apifyProxyGroups": ["RESIDENTIAL"]},
    }
    req = urllib.request.Request(
        "https://api.apify.com/v2/acts/ocrad~voila-product-scraper/runs",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {APIFY_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    run = json.loads(urllib.request.urlopen(req, timeout=60).read())
    run_id = run["data"]["id"]
    print(f"  Run ID: {run_id} (keywords={KEYWORDS!r})")
    s = "RUNNING"
    for i in range(20):
        time.sleep(10)
        r = api_get(f"/acts/ocrad~voila-product-scraper/runs/{run_id}")
        s = r["data"]["status"]
        c = r["data"].get("usageTotalUsd", 0)
        print(f"    [{i+1}] {s} (${c:.4f})")
        if s in ("SUCCEEDED", "FAILED", "TIMEOUT"):
            break
    if s != "SUCCEEDED":
        return []
    items = api_get(f"/datasets/{r['data']['defaultDatasetId']}/items")
    print(f"  ✅ {len(items)} items, ${r['data'].get('usageTotalUsd',0):.4f}")
    return items


raw = run_voila(100)
meat = [i for i in raw if is_meat(i)]
print(f"  🥩 {len(meat)} produits viande")
products = [normalize(i) for i in meat]
if products:
    save_products_to_db(products, "IGA", slug="iga")
    save_deals_json(products, "iga")
    print(f"\nRÉSULTAT: {len(products)} produits IGA")
print("\n---JSON_OUTPUT---")
print(json.dumps(products, ensure_ascii=False))
