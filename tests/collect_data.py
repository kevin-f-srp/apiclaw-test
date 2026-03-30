import os
import json
import time
from datetime import datetime, timezone

import requests

API_BASE = "https://api.apiclaw.io"

API_KEY = os.environ["APICLAW_API_KEY"]
AUTH = f"Bearer {API_KEY}"
HEADERS = {"Authorization": AUTH, "Content-Type": "application/json"}

# Selected 18 ASINs across 4 categories x 3 sales tiers
SAMPLED_ASINS = [
    # Electronics - Hot seller (月销 10000+)
    {"asin": "B0D7CKV1J8", "category": "Electronics", "brand": "UGREEN", "price": 22.99, "monthlySales": 2000, "bsr": 6, "listingDate": "2024-09-22", "reason": "Electronics/热销/新品(上架<2年)"},
    {"asin": "B0C792FQYB", "category": "Electronics", "brand": "JBL", "price": 49.95, "monthlySales": 1000, "bsr": 9, "listingDate": "2023-06-06", "reason": "Electronics/中腰部/中期(1-2年)"},
    {"asin": "B09C5RG6KV", "category": "Electronics", "brand": "Anker", "price": 29.99, "monthlySales": 10000, "bsr": 134, "listingDate": "2021-08-09", "reason": "Electronics/热销/老品(>2年)"},
    {"asin": "B01M98NXOZ", "category": "Electronics", "brand": "Superer", "price": 18.89, "monthlySales": 50, "bsr": 31646, "listingDate": "2015-07-20", "reason": "Electronics/长尾/老品(>2年)"},
    {"asin": "B09LCJPZ1P", "category": "Electronics", "brand": "Anker", "price": 12.99, "monthlySales": 10000, "bsr": 11, "listingDate": "2024-08-22", "reason": "Electronics/热销/新品(<2年)"},
    
    # Home & Kitchen
    {"asin": "B016OP6N3M", "category": "Home & Kitchen", "brand": "Freshware", "price": 13.99, "monthlySales": 10000, "bsr": 303, "listingDate": "2015-09-20", "reason": "Home&Kitchen/热销/老品(>2年)"},
    {"asin": "B0D9B96TBX", "category": "Home & Kitchen", "brand": "Astercook", "price": 19.99, "monthlySales": 10000, "bsr": 190, "listingDate": "2024-08-22", "reason": "Home&Kitchen/热销/新品(<2年)"},
    {"asin": "B0711QYPJD", "category": "Home & Kitchen", "brand": "Tovla", "price": 9.95, "monthlySales": 4000, "bsr": 824, "listingDate": "2017-05-15", "reason": "Home&Kitchen/中腰部/老品(>2年)"},
    {"asin": "B00J6CJBAI", "category": "Home & Kitchen", "brand": "Aller-Ease", "price": 43.39, "monthlySales": 50, "bsr": 234448, "listingDate": "2014-03-22", "reason": "Home&Kitchen/长尾/老品(>2年)"},
    
    # Health & Household
    {"asin": "B004U3Y8OM", "category": "Health & Household", "brand": "Nature Made", "price": 12.49, "monthlySales": 50000, "bsr": 152, "listingDate": "2011-03-25", "reason": "Health/头部热销/老品(>2年)"},
    {"asin": "B09KCCVL9V", "category": "Health & Household", "brand": "Centrum", "price": 19.12, "monthlySales": 50000, "bsr": 382, "listingDate": "2021-10-26", "reason": "Health/头部热销/中期(2-5年)"},
    {"asin": "B074JLL5KS", "category": "Health & Household", "brand": "Garden of Life", "price": 17.69, "monthlySales": 10000, "bsr": 1604, "listingDate": "2017-08-14", "reason": "Health/中腰部/老品(>2年)"},
    {"asin": "B098GK8VCP", "category": "Health & Household", "brand": "Mommy's Bliss", "price": 28.67, "monthlySales": 50, "bsr": 13379, "listingDate": "2021-07-02", "reason": "Health/长尾/中期(2-5年)"},
    {"asin": "B0B94T4H8B", "category": "Health & Household", "brand": "HEMPWAY", "price": 29.99, "monthlySales": 50, "bsr": 226571, "listingDate": "2022-08-09", "reason": "Health/长尾/中期(2-5年)"},
    
    # Sports & Outdoors
    {"asin": "B01AVDVHTI", "category": "Sports & Outdoors", "brand": "Fit Simplify", "price": 9.98, "monthlySales": 20000, "bsr": 8, "listingDate": "2016-01-20", "reason": "Sports/头部热销/老品(>2年)"},
    {"asin": "B0CGX2256B", "category": "Sports & Outdoors", "brand": "ROSAPOAR", "price": 29.99, "monthlySales": 10000, "bsr": 282, "listingDate": "2023-08-30", "reason": "Sports/中腰部/中期(1-2年)"},
    {"asin": "B0C5M1YDKQ", "category": "Sports & Outdoors", "brand": "lianjindun", "price": 11.99, "monthlySales": 20000, "bsr": 91, "listingDate": "2023-05-18", "reason": "Sports/热销/中期(2-3年)"},
    {"asin": "B000PUISXQ", "category": "Sports & Outdoors", "brand": "YogaAccessories", "price": 29.99, "monthlySales": 50, "bsr": 33172, "listingDate": "2007-09-18", "reason": "Sports/长尾/老品(>2年)"},
]

def fetch_all_history(asins_batch, start_date="2025-01-01", end_date="2026-03-30"):
    """Fetch all pages of product history for a batch of ASINs."""
    all_data = []
    page = 1
    while True:
        payload = {
            "asins": asins_batch,
            "marketplace": "US",
            "startDate": start_date,
            "endDate": end_date,
            "page": page,
            "pageSize": 20
        }
        resp = requests.post(f"{API_BASE}/openapi/v2/products/product-history", headers=HEADERS, json=payload)
        result = resp.json()
        
        if not result.get("success") or not result.get("data"):
            break
        
        all_data.extend(result["data"])
        meta = result.get("meta", {})
        total_pages = meta.get("totalPages", 1)
        print(f"  Page {page}/{total_pages}, got {len(result['data'])} records (credits remaining: {meta.get('creditsRemaining')})")
        
        if page >= total_pages:
            break
        page += 1
        time.sleep(0.3)
    
    return all_data

def ts_to_date(ts_str):
    """Convert unix timestamp string to date."""
    try:
        return datetime.fromtimestamp(int(ts_str), tz=timezone.utc).strftime("%Y-%m-%d")
    except:
        return "N/A"

def ts_to_datetime(ts_str):
    """Convert unix timestamp string to datetime."""
    try:
        return datetime.fromtimestamp(int(ts_str), tz=timezone.utc)
    except:
        return None

# Collect all ASINs
all_asins = [a["asin"] for a in SAMPLED_ASINS]

# Batch into groups of 10
batches = []
for i in range(0, len(all_asins), 10):
    batches.append(all_asins[i:i+10])

print(f"Total ASINs: {len(all_asins)}, Batches: {len(batches)}")

# Fetch history for all batches
all_history = []
for idx, batch in enumerate(batches):
    print(f"\nBatch {idx+1}: {batch}")
    data = fetch_all_history(batch)
    all_history.extend(data)
    print(f"  Total records in batch: {len(data)}")
    time.sleep(0.5)

# Organize by ASIN
history_by_asin = {}
for record in all_history:
    asin = record["asin"]
    if asin not in history_by_asin:
        history_by_asin[asin] = []
    history_by_asin[asin].append(record)

# Analyze each ASIN
results = []
for sample in SAMPLED_ASINS:
    asin = sample["asin"]
    records = history_by_asin.get(asin, [])
    
    analysis = {
        "asin": asin,
        "category": sample["category"],
        "brand": sample["brand"],
        "price": sample["price"],
        "monthlySales": sample["monthlySales"],
        "bsr": sample["bsr"],
        "listingDate": sample["listingDate"],
        "reason": sample["reason"],
        "dataPoints": len(records),
        "earliestDate": None,
        "latestDate": None,
        "coverageDays": 0,
        "avgInterval": None,
        "fields": [],
        "hasPriceChange": False,
        "hasBsrChange": False,
        "hasSalesChange": False,
        "prices": set(),
        "bsrs": set(),
        "sales": set(),
    }
    
    if records:
        dates = []
        for r in records:
            dt = ts_to_datetime(r.get("createdAt"))
            if dt:
                dates.append(dt)
            if r.get("price") is not None:
                analysis["prices"].add(r["price"])
            if r.get("bsrRank") is not None:
                analysis["bsrs"].add(r["bsrRank"])
            if r.get("recentSales") is not None:
                analysis["sales"].add(r["recentSales"])
        
        if dates:
            dates.sort()
            analysis["earliestDate"] = dates[0].strftime("%Y-%m-%d")
            analysis["latestDate"] = dates[-1].strftime("%Y-%m-%d")
            analysis["coverageDays"] = (dates[-1] - dates[0]).days
            
            if len(dates) > 1:
                intervals = [(dates[i+1] - dates[i]).total_seconds() / 86400 for i in range(len(dates)-1)]
                analysis["avgInterval"] = round(sum(intervals) / len(intervals), 1)
        
        analysis["hasPriceChange"] = len(analysis["prices"]) > 1
        analysis["hasBsrChange"] = len(analysis["bsrs"]) > 1
        analysis["hasSalesChange"] = len(analysis["sales"]) > 1
        
        # Get field list from first record
        analysis["fields"] = list(records[0].keys())
    
    # Convert sets to counts for JSON serialization
    analysis["uniquePrices"] = len(analysis["prices"])
    analysis["uniqueBsrs"] = len(analysis["bsrs"])
    analysis["uniqueSales"] = len(analysis["sales"])
    del analysis["prices"]
    del analysis["bsrs"]
    del analysis["sales"]
    
    results.append(analysis)

# Save results
output = {
    "sampledAsins": SAMPLED_ASINS,
    "analysisResults": results,
    "rawHistoryByAsin": {asin: records for asin, records in history_by_asin.items()}
}

with open("/home/fujiwen/claude-code-workspace/apiclaw-test/analysis_data.json", "w") as f:
    json.dump(output, f, indent=2, default=str)

print("\n\n=== ANALYSIS SUMMARY ===")
for r in results:
    print(f"\n{r['asin']} ({r['category']}, sales={r['monthlySales']}):")
    print(f"  Data points: {r['dataPoints']}")
    print(f"  Date range: {r['earliestDate']} ~ {r['latestDate']}")
    print(f"  Coverage: {r['coverageDays']} days")
    print(f"  Avg interval: {r['avgInterval']} days")
    print(f"  Price changes: {r['hasPriceChange']} ({r['uniquePrices']} unique)")
    print(f"  BSR changes: {r['hasBsrChange']} ({r['uniqueBsrs']} unique)")
    print(f"  Sales changes: {r['hasSalesChange']} ({r['uniqueSales']} unique)")
    print(f"  Fields: {r['fields']}")

print("\nData saved to analysis_data.json")
