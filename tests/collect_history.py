#!/usr/bin/env python3
"""
APIClaw product-history 数据覆盖验证 — 5000 ASIN 采样
分两步：
  Step 1: 从 products/search 采集 ASIN（覆盖多品类、多销量梯度）
  Step 2: 批量查询 product-history
"""

import json
import os
import sys
import time
from datetime import datetime, timezone
from collections import defaultdict

import requests

API_BASE = "https://api.apiclaw.io"

API_KEY = os.environ["APICLAW_API_KEY"]
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}
OUTPUT_DIR = "/home/fujiwen/claude-code-workspace/apiclaw-test"
ASIN_FILE = os.path.join(OUTPUT_DIR, "sampled_asins.jsonl")
HISTORY_FILE = os.path.join(OUTPUT_DIR, "history_results.jsonl")
PROGRESS_FILE = os.path.join(OUTPUT_DIR, "progress.json")

TARGET_ASINS = 5000

# 采样计划：品类 x 排序方式 x 页数
# 每页20条，需要 5000/20 = 250 页，分散到多个品类和排序方式
SEARCH_PLANS = [
    # (keyword, categoryPath, sortBy, sortOrder, pages, description)
    # --- Electronics ---
    ("bluetooth earbuds", ["Electronics", "Headphones, Earbuds & Accessories"], "atLeastMonthlySales", "desc", 15, "Electronics/耳机/热销"),
    ("bluetooth earbuds", ["Electronics", "Headphones, Earbuds & Accessories"], "atLeastMonthlySales", "asc", 10, "Electronics/耳机/长尾"),
    ("phone charger", ["Electronics", "Cell Phones & Accessories"], "atLeastMonthlySales", "desc", 10, "Electronics/手机配件/热销"),
    ("phone charger", ["Electronics", "Cell Phones & Accessories"], "atLeastMonthlySales", "asc", 5, "Electronics/手机配件/长尾"),
    ("laptop", ["Electronics", "Computers & Accessories"], "atLeastMonthlySales", "desc", 10, "Electronics/电脑/热销"),
    ("usb cable", ["Electronics"], "atLeastMonthlySales", "desc", 8, "Electronics/USB线/热销"),
    ("usb cable", ["Electronics"], "bsr", "asc", 5, "Electronics/USB线/BSR低"),
    # --- Home & Kitchen ---
    ("kitchen knife", ["Home & Kitchen", "Kitchen & Dining"], "atLeastMonthlySales", "desc", 15, "Home/厨刀/热销"),
    ("kitchen knife", ["Home & Kitchen", "Kitchen & Dining"], "atLeastMonthlySales", "asc", 10, "Home/厨刀/长尾"),
    ("bedding", ["Home & Kitchen", "Bedding"], "atLeastMonthlySales", "desc", 15, "Home/床品/热销"),
    ("bedding", ["Home & Kitchen", "Bedding"], "atLeastMonthlySales", "asc", 8, "Home/床品/长尾"),
    ("vacuum", ["Home & Kitchen", "Vacuums & Floor Care"], "atLeastMonthlySales", "desc", 10, "Home/吸尘器/热销"),
    ("candle", ["Home & Kitchen"], "atLeastMonthlySales", "desc", 8, "Home/蜡烛/热销"),
    # --- Health & Household ---
    ("vitamins", ["Health & Household"], "atLeastMonthlySales", "desc", 15, "Health/维生素/热销"),
    ("vitamins", ["Health & Household"], "atLeastMonthlySales", "asc", 10, "Health/维生素/长尾"),
    ("protein powder", ["Health & Household"], "atLeastMonthlySales", "desc", 10, "Health/蛋白粉/热销"),
    ("toothpaste", ["Health & Household"], "atLeastMonthlySales", "desc", 8, "Health/牙膏/热销"),
    # --- Sports & Outdoors ---
    ("yoga mat", ["Sports & Outdoors"], "atLeastMonthlySales", "desc", 10, "Sports/瑜伽垫/热销"),
    ("yoga mat", ["Sports & Outdoors"], "atLeastMonthlySales", "asc", 8, "Sports/瑜伽垫/长尾"),
    ("resistance bands", ["Sports & Outdoors"], "atLeastMonthlySales", "desc", 10, "Sports/弹力带/热销"),
    ("water bottle", ["Sports & Outdoors"], "atLeastMonthlySales", "desc", 10, "Sports/水壶/热销"),
    # --- Beauty & Personal Care ---
    ("shampoo", ["Beauty & Personal Care"], "atLeastMonthlySales", "desc", 10, "Beauty/洗发水/热销"),
    ("shampoo", ["Beauty & Personal Care"], "atLeastMonthlySales", "asc", 5, "Beauty/洗发水/长尾"),
    ("sunscreen", ["Beauty & Personal Care"], "atLeastMonthlySales", "desc", 8, "Beauty/防晒/热销"),
    # --- Pet Supplies ---
    ("dog food", ["Pet Supplies", "Dogs", "Food"], "atLeastMonthlySales", "desc", 10, "Pet/狗粮/热销"),
    ("cat litter", ["Pet Supplies", "Cats"], "atLeastMonthlySales", "desc", 8, "Pet/猫砂/热销"),
    # --- Toys & Games ---
    ("lego", ["Toys & Games"], "atLeastMonthlySales", "desc", 10, "Toys/乐高/热销"),
    ("puzzle", ["Toys & Games"], "atLeastMonthlySales", "desc", 8, "Toys/拼图/热销"),
    # --- Tools ---
    ("drill", ["Tools & Home Improvement"], "atLeastMonthlySales", "desc", 8, "Tools/电钻/热销"),
    # --- Automotive ---
    ("car phone mount", ["Automotive"], "atLeastMonthlySales", "desc", 8, "Auto/车载手机架/热销"),
]


def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {"step": "search", "search_idx": 0, "search_page": 1, "history_batch": 0, "asin_count": 0}


def save_progress(prog):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(prog, f)


def load_existing_asins():
    asins = set()
    if os.path.exists(ASIN_FILE):
        with open(ASIN_FILE) as f:
            for line in f:
                try:
                    d = json.loads(line)
                    asins.add(d["asin"])
                except:
                    pass
    return asins


def step1_collect_asins():
    """从 products/search 采集 ASIN"""
    prog = load_progress()
    if prog["step"] != "search":
        print(f"Step 1 already done. {prog['asin_count']} ASINs collected.")
        return

    existing = load_existing_asins()
    print(f"Resuming from plan_idx={prog['search_idx']}, page={prog['search_page']}, existing={len(existing)} ASINs")

    with open(ASIN_FILE, "a") as fout:
        plan_idx = prog["search_idx"]
        while plan_idx < len(SEARCH_PLANS) and len(existing) < TARGET_ASINS:
            keyword, cat_path, sort_by, sort_order, max_pages, desc = SEARCH_PLANS[plan_idx]
            start_page = prog["search_page"] if plan_idx == prog["search_idx"] else 1

            for page in range(start_page, max_pages + 1):
                if len(existing) >= TARGET_ASINS:
                    break

                body = {
                    "keyword": keyword,
                    "marketplace": "US",
                    "categoryPath": cat_path,
                    "page": page,
                    "pageSize": 20,
                    "sortBy": sort_by,
                    "sortOrder": sort_order,
                }

                try:
                    resp = requests.post(f"{API_BASE}/openapi/v2/products/search", headers=HEADERS, json=body, timeout=30)
                    data = resp.json()
                except Exception as e:
                    print(f"  ERROR: {e}, retrying in 2s...")
                    time.sleep(2)
                    continue

                if not data.get("success") or not data.get("data"):
                    print(f"  [{desc}] page {page}: no data, moving on")
                    break

                new_count = 0
                for p in data["data"]:
                    asin = p.get("asin")
                    if asin and asin not in existing:
                        existing.add(asin)
                        new_count += 1
                        record = {
                            "asin": asin,
                            "keyword": keyword,
                            "categoryPath": p.get("categoryPath", []),
                            "rootCategory": p.get("categoryPath", ["?"])[0],
                            "brandName": p.get("brandName"),
                            "price": p.get("price"),
                            "monthlySales": p.get("atLeastMonthlySales"),
                            "bsr": p.get("bsrRank"),
                            "listingDate": p.get("listingDate"),
                            "rating": p.get("rating"),
                            "ratingCount": p.get("ratingCount"),
                            "fulfillment": p.get("fulfillment"),
                            "searchDesc": desc,
                        }
                        fout.write(json.dumps(record, ensure_ascii=False) + "\n")

                credits = data.get("meta", {}).get("creditsRemaining", "?")
                total_results = data.get("meta", {}).get("total", "?")
                print(f"  [{desc}] page {page}/{max_pages}: +{new_count} new, total={len(existing)}, pool={total_results}, credits={credits}")

                prog["search_idx"] = plan_idx
                prog["search_page"] = page + 1
                prog["asin_count"] = len(existing)
                save_progress(prog)

                time.sleep(0.3)

            plan_idx += 1

    prog["step"] = "history"
    prog["asin_count"] = len(existing)
    prog["history_batch"] = 0
    save_progress(prog)
    print(f"\nStep 1 complete: {len(existing)} ASINs collected.")


def step2_collect_history():
    """批量查询 product-history"""
    prog = load_progress()
    if prog["step"] != "history":
        print("Step 1 not done yet. Run step1 first.")
        return

    # Load all ASINs
    all_asins = []
    with open(ASIN_FILE) as f:
        for line in f:
            try:
                d = json.loads(line)
                all_asins.append(d["asin"])
            except:
                pass

    print(f"Total ASINs to query: {len(all_asins)}")

    # Split into batches of 10
    batches = [all_asins[i:i+10] for i in range(0, len(all_asins), 10)]
    start_batch = prog.get("history_batch", 0)
    print(f"Total batches: {len(batches)}, resuming from batch {start_batch}")

    # Load existing history results to skip
    existing_history = set()
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE) as f:
            for line in f:
                try:
                    d = json.loads(line)
                    existing_history.add(d["asin"])
                except:
                    pass
    print(f"Already have history for {len(existing_history)} ASINs")

    with open(HISTORY_FILE, "a") as fout:
        for batch_idx in range(start_batch, len(batches)):
            batch = batches[batch_idx]

            # Skip if all ASINs in batch already done
            if all(a in existing_history for a in batch):
                continue

            body = {
                "asins": batch,
                "startDate": "2025-01-01",
                "endDate": "2026-03-30",
                "page": 1,
                "pageSize": 20,
            }

            all_records = []
            page = 1
            while True:
                body["page"] = page
                try:
                    resp = requests.post(f"{API_BASE}/openapi/v2/products/product-history", headers=HEADERS, json=body, timeout=30)
                    data = resp.json()
                except Exception as e:
                    print(f"  Batch {batch_idx} page {page} ERROR: {e}, retrying...")
                    time.sleep(2)
                    continue

                if not data.get("success") or not data.get("data"):
                    break

                all_records.extend(data["data"])
                total_pages = data.get("meta", {}).get("totalPages", 1)
                if page >= total_pages:
                    break
                page += 1
                time.sleep(0.2)

            # Group by ASIN
            by_asin = defaultdict(list)
            for r in all_records:
                by_asin[r["asin"]].append(r)

            # Write results for each ASIN in batch
            for asin in batch:
                if asin in existing_history:
                    continue
                records = by_asin.get(asin, [])
                # Parse timestamps
                points = []
                for r in records:
                    try:
                        ts = int(r["createdAt"])
                        dt = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
                    except:
                        dt = None
                    points.append({
                        "date": dt,
                        "price": r.get("price"),
                        "bsrRank": r.get("bsrRank"),
                        "subBsrRank": r.get("subBsrRank"),
                        "recentSales": r.get("recentSales"),
                    })

                # Sort by date
                points.sort(key=lambda x: x["date"] or "")

                # Compute stats
                dates = [p["date"] for p in points if p["date"]]
                prices = [p["price"] for p in points if p["price"] is not None]
                bsrs = [p["bsrRank"] for p in points if p["bsrRank"] is not None]
                sales = [p["recentSales"] for p in points if p["recentSales"] is not None]

                result = {
                    "asin": asin,
                    "dataPoints": len(points),
                    "earliestDate": dates[0] if dates else None,
                    "latestDate": dates[-1] if dates else None,
                    "coverageDays": (datetime.strptime(dates[-1], "%Y-%m-%d") - datetime.strptime(dates[0], "%Y-%m-%d")).days if len(dates) >= 2 else 0,
                    "uniquePrices": len(set(prices)),
                    "uniqueBsrs": len(set(bsrs)),
                    "uniqueSales": len(set(sales)),
                    "priceMin": min(prices) if prices else None,
                    "priceMax": max(prices) if prices else None,
                    "bsrMin": min(bsrs) if bsrs else None,
                    "bsrMax": max(bsrs) if bsrs else None,
                    "salesMin": min(sales) if sales else None,
                    "salesMax": max(sales) if sales else None,
                }
                fout.write(json.dumps(result, ensure_ascii=False) + "\n")
                existing_history.add(asin)

            credits = data.get("meta", {}).get("creditsRemaining", "?") if data.get("meta") else "?"
            if batch_idx % 20 == 0:
                print(f"  Batch {batch_idx}/{len(batches)} done, history for {len(existing_history)} ASINs, credits={credits}")

            prog["history_batch"] = batch_idx + 1
            save_progress(prog)

            time.sleep(0.3)

    prog["step"] = "done"
    save_progress(prog)
    print(f"\nStep 2 complete: history for {len(existing_history)} ASINs.")


def generate_report():
    """生成分析报告"""
    # Load ASIN metadata
    asin_meta = {}
    with open(ASIN_FILE) as f:
        for line in f:
            try:
                d = json.loads(line)
                asin_meta[d["asin"]] = d
            except:
                pass

    # Load history results
    history = {}
    with open(HISTORY_FILE) as f:
        for line in f:
            try:
                d = json.loads(line)
                history[d["asin"]] = d
            except:
                pass

    # Merge
    merged = []
    for asin, meta in asin_meta.items():
        h = history.get(asin, {})
        merged.append({**meta, **h})

    total = len(merged)
    has_data = [m for m in merged if m.get("dataPoints", 0) > 0]
    no_data = [m for m in merged if m.get("dataPoints", 0) == 0]

    # --- Compute stats ---
    data_points_list = [m["dataPoints"] for m in merged]
    coverage_days_list = [m.get("coverageDays", 0) for m in has_data]

    # Sales tiers
    def sales_tier(m):
        s = m.get("monthlySales", 0) or 0
        if s >= 10000: return "A: 10,000+"
        if s >= 1000: return "B: 1,000-9,999"
        if s >= 100: return "C: 100-999"
        return "D: <100"

    # Root category
    def root_cat(m):
        return m.get("rootCategory", "Unknown")

    # Listing age
    def listing_age(m):
        ld = m.get("listingDate")
        if not ld:
            return "Unknown"
        try:
            d = datetime.strptime(ld, "%Y-%m-%d")
            if d < datetime(2023, 1, 1):
                return "老品(2023前)"
            elif d < datetime(2025, 1, 1):
                return "中期(2023-2024)"
            else:
                return "新品(2025后)"
        except:
            return "Unknown"

    def percentile(lst, p):
        if not lst:
            return None
        s = sorted(lst)
        idx = int(len(s) * p / 100)
        return s[min(idx, len(s)-1)]

    def median(lst):
        return percentile(lst, 50)

    def avg(lst):
        return sum(lst) / len(lst) if lst else None

    # Group stats helper
    def group_stats(items, label):
        n = len(items)
        if n == 0:
            return None
        dp = [m.get("dataPoints", 0) for m in items]
        cd = [m.get("coverageDays", 0) for m in items if m.get("dataPoints", 0) > 0]
        has = [m for m in items if m.get("dataPoints", 0) > 0]
        zero = n - len(has)
        price_change = sum(1 for m in items if m.get("uniquePrices", 0) > 1)
        bsr_change = sum(1 for m in items if m.get("uniqueBsrs", 0) > 1)
        sales_change = sum(1 for m in items if m.get("uniqueSales", 0) > 1)

        # earliest date across group
        dates = [m.get("earliestDate") for m in items if m.get("earliestDate")]
        earliest = min(dates) if dates else "N/A"
        latest_dates = [m.get("latestDate") for m in items if m.get("latestDate")]
        latest = max(latest_dates) if latest_dates else "N/A"

        return {
            "label": label,
            "count": n,
            "zeroData": zero,
            "zeroRate": f"{zero/n*100:.1f}%",
            "avgDataPoints": f"{avg(dp):.1f}",
            "medianDataPoints": median(dp),
            "p25DataPoints": percentile(dp, 25),
            "p75DataPoints": percentile(dp, 75),
            "maxDataPoints": max(dp) if dp else 0,
            "avgCoverageDays": f"{avg(cd):.1f}" if cd else "N/A",
            "medianCoverageDays": median(cd) if cd else "N/A",
            "earliest": earliest,
            "latest": latest,
            "priceChangeRate": f"{price_change/n*100:.1f}%",
            "bsrChangeRate": f"{bsr_change/n*100:.1f}%",
            "salesChangeRate": f"{sales_change/n*100:.1f}%",
        }

    # Overall
    overall = group_stats(merged, "全部")

    # By sales tier
    tiers = defaultdict(list)
    for m in merged:
        tiers[sales_tier(m)].append(m)
    by_tier = {k: group_stats(v, k) for k, v in sorted(tiers.items())}

    # By root category
    cats = defaultdict(list)
    for m in merged:
        cats[root_cat(m)].append(m)
    by_cat = {k: group_stats(v, k) for k, v in sorted(cats.items())}

    # By listing age
    ages = defaultdict(list)
    for m in merged:
        ages[listing_age(m)].append(m)
    by_age = {k: group_stats(v, k) for k, v in sorted(ages.items())}

    # --- Write report ---
    report_path = os.path.join(OUTPUT_DIR, "report_bug2_verification.md")
    with open(report_path, "w") as f:
        f.write("# APIClaw product-history 数据覆盖水平验证报告\n\n")
        f.write(f"**验证日期**：2026-03-30\n")
        f.write(f"**API版本**：/openapi/v2/products/product-history\n")
        f.write(f"**请求时间范围**：2025-01-01 ~ 2026-03-30（约15个月）\n")
        f.write(f"**采样总量**：{total} 个 ASIN\n\n")
        f.write("---\n\n")

        # 1. 采样方法
        f.write("## 1. 采样方法\n\n")
        f.write("### 1.1 采样维度\n\n")
        f.write("从三个维度交叉采样，覆盖真实使用场景：\n\n")
        f.write("- **品类多样性**：Electronics、Home & Kitchen、Health & Household、Sports & Outdoors、Beauty & Personal Care、Pet Supplies、Toys & Games、Tools & Home Improvement、Automotive 共9个大类\n")
        f.write("- **销量梯度**：通过 sortBy=atLeastMonthlySales 的升序/降序分别获取热销品和长尾品\n")
        f.write("- **上架时间**：通过 listingDate 字段区分老品/中期/新品（注：listingDate 的准确定义未在API文档中说明）\n\n")

        f.write("### 1.2 采样来源\n\n")
        f.write("使用 `products/search` 接口，共执行以下采样计划：\n\n")
        f.write("| 品类 | 关键词 | 排序 | 页数 | 说明 |\n")
        f.write("|------|--------|------|------|------|\n")
        for kw, cat, sb, so, pages, desc in SEARCH_PLANS:
            cat_str = " > ".join(cat)
            f.write(f"| {cat_str} | {kw} | {sb} {so} | {pages} | {desc} |\n")
        f.write(f"\n每页20条，去重后共获取 **{total}** 个唯一 ASIN。\n\n")

        f.write("### 1.3 product-history 查询方式\n\n")
        f.write("- 统一查询范围：startDate=2025-01-01, endDate=2026-03-30（约15个月）\n")
        f.write("- 每批最多10个ASIN，共分约 {} 批\n".format((total + 9) // 10))
        f.write("- 每批翻页获取全部数据（pageSize=20）\n\n")

        # 2. 采样分布
        f.write("---\n\n## 2. 采样分布\n\n")
        f.write("### 2.1 按一级类目\n\n")
        f.write("| 一级类目 | ASIN数 | 占比 |\n")
        f.write("|---------|--------|------|\n")
        for cat_name in sorted(cats.keys(), key=lambda x: -len(cats[x])):
            cnt = len(cats[cat_name])
            f.write(f"| {cat_name} | {cnt} | {cnt/total*100:.1f}% |\n")

        f.write("\n### 2.2 按销量梯度\n\n")
        f.write("| 销量梯度 | ASIN数 | 占比 |\n")
        f.write("|---------|--------|------|\n")
        for tier_name in sorted(tiers.keys()):
            cnt = len(tiers[tier_name])
            f.write(f"| {tier_name} | {cnt} | {cnt/total*100:.1f}% |\n")

        f.write("\n### 2.3 按上架时间\n\n")
        f.write("| 上架时间 | ASIN数 | 占比 |\n")
        f.write("|---------|--------|------|\n")
        for age_name in sorted(ages.keys()):
            cnt = len(ages[age_name])
            f.write(f"| {age_name} | {cnt} | {cnt/total*100:.1f}% |\n")

        # 3. 整体统计
        f.write("\n---\n\n## 3. 整体统计\n\n")
        f.write("| 指标 | 值 |\n")
        f.write("|------|----|\n")
        f.write(f"| 采样 ASIN 总数 | {total} |\n")
        f.write(f"| 有数据返回的 ASIN | {len(has_data)} ({len(has_data)/total*100:.1f}%) |\n")
        f.write(f"| 无数据返回的 ASIN | {len(no_data)} ({len(no_data)/total*100:.1f}%) |\n")
        f.write(f"| 数据点总数 | {sum(data_points_list)} |\n")
        f.write(f"| 请求时间范围 | 2025-01-01 ~ 2026-03-30（约15个月） |\n")
        f.write(f"| 实际最早数据点 | {overall['earliest']} |\n")
        f.write(f"| 实际最新数据点 | {overall['latest']} |\n")
        f.write(f"| 每ASIN数据点 — 平均 | {overall['avgDataPoints']} |\n")
        f.write(f"| 每ASIN数据点 — 中位数 | {overall['medianDataPoints']} |\n")
        f.write(f"| 每ASIN数据点 — P25/P75 | {overall['p25DataPoints']} / {overall['p75DataPoints']} |\n")
        f.write(f"| 每ASIN数据点 — 最大值 | {overall['maxDataPoints']} |\n")
        f.write(f"| 覆盖天数 — 平均 | {overall['avgCoverageDays']} |\n")
        f.write(f"| 覆盖天数 — 中位数 | {overall['medianCoverageDays']} |\n")
        f.write(f"| 有价格变化的 ASIN | {overall['priceChangeRate']} |\n")
        f.write(f"| 有BSR变化的 ASIN | {overall['bsrChangeRate']} |\n")
        f.write(f"| 有销量变化的 ASIN | {overall['salesChangeRate']} |\n")

        # 4. 按销量梯度分组
        f.write("\n---\n\n## 4. 按销量梯度分组\n\n")
        f.write("| 销量梯度 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | P25/P75 | 平均覆盖天数 | 中位覆盖天数 | 价格变化率 | BSR变化率 | 销量变化率 |\n")
        f.write("|---------|--------|-----------|-----------|-----------|---------|-------------|-------------|-----------|----------|----------|\n")
        for tier_name in sorted(by_tier.keys()):
            s = by_tier[tier_name]
            f.write(f"| {s['label']} | {s['count']} | {s['zeroRate']} | {s['avgDataPoints']} | {s['medianDataPoints']} | {s['p25DataPoints']}/{s['p75DataPoints']} | {s['avgCoverageDays']} | {s['medianCoverageDays']} | {s['priceChangeRate']} | {s['bsrChangeRate']} | {s['salesChangeRate']} |\n")

        # 5. 按品类分组
        f.write("\n---\n\n## 5. 按一级类目分组\n\n")
        f.write("| 一级类目 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | 平均覆盖天数 | 中位覆盖天数 | 最早数据 | 最新数据 |\n")
        f.write("|---------|--------|-----------|-----------|-----------|-------------|-------------|---------|--------|\n")
        for cat_name in sorted(by_cat.keys(), key=lambda x: -by_cat[x]["count"]):
            s = by_cat[cat_name]
            f.write(f"| {s['label']} | {s['count']} | {s['zeroRate']} | {s['avgDataPoints']} | {s['medianDataPoints']} | {s['avgCoverageDays']} | {s['medianCoverageDays']} | {s['earliest']} | {s['latest']} |\n")

        # 6. 按上架时间分组
        f.write("\n---\n\n## 6. 按上架时间分组\n\n")
        f.write("| 上架时间 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | 平均覆盖天数 | 价格变化率 | BSR变化率 | 销量变化率 |\n")
        f.write("|---------|--------|-----------|-----------|-----------|-------------|-----------|----------|----------|\n")
        for age_name in sorted(by_age.keys()):
            s = by_age[age_name]
            f.write(f"| {s['label']} | {s['count']} | {s['zeroRate']} | {s['avgDataPoints']} | {s['medianDataPoints']} | {s['avgCoverageDays']} | {s['priceChangeRate']} | {s['bsrChangeRate']} | {s['salesChangeRate']} |\n")

        # 7. 数据深度分布
        f.write("\n---\n\n## 7. 数据深度分布\n\n")
        f.write("### 7.1 数据点数量分布\n\n")
        dp_dist = defaultdict(int)
        for dp in data_points_list:
            if dp == 0:
                dp_dist["0"] += 1
            elif dp <= 2:
                dp_dist["1-2"] += 1
            elif dp <= 5:
                dp_dist["3-5"] += 1
            elif dp <= 10:
                dp_dist["6-10"] += 1
            elif dp <= 15:
                dp_dist["11-15"] += 1
            else:
                dp_dist["16+"] += 1

        f.write("| 数据点数量 | ASIN数 | 占比 |\n")
        f.write("|-----------|--------|------|\n")
        for bucket in ["0", "1-2", "3-5", "6-10", "11-15", "16+"]:
            cnt = dp_dist.get(bucket, 0)
            f.write(f"| {bucket} | {cnt} | {cnt/total*100:.1f}% |\n")

        f.write("\n### 7.2 覆盖天数分布（仅有数据的ASIN）\n\n")
        cd_dist = defaultdict(int)
        for cd in coverage_days_list:
            if cd == 0:
                cd_dist["0（仅1个数据点）"] += 1
            elif cd <= 14:
                cd_dist["1-14天"] += 1
            elif cd <= 30:
                cd_dist["15-30天"] += 1
            elif cd <= 45:
                cd_dist["31-45天"] += 1
            elif cd <= 60:
                cd_dist["46-60天"] += 1
            else:
                cd_dist["60天以上"] += 1

        f.write("| 覆盖天数 | ASIN数 | 占比 |\n")
        f.write("|---------|--------|------|\n")
        has_data_count = len(has_data)
        for bucket in ["0（仅1个数据点）", "1-14天", "15-30天", "31-45天", "46-60天", "60天以上"]:
            cnt = cd_dist.get(bucket, 0)
            f.write(f"| {bucket} | {cnt} | {cnt/has_data_count*100:.1f}% |\n")

        # 8. 数据局限性
        f.write("\n---\n\n## 8. 数据局限性说明\n\n")
        f.write("1. **采样偏差**：ASIN通过 products/search 的 keyword 搜索获取，无法覆盖全站所有品类。采样集中在有搜索量的品类。\n")
        f.write("2. **listingDate 定义不明**：API文档未说明 listingDate 的准确含义（首次上架日期 vs 首次被采集日期），按上架时间分组的结论需谨慎解读。\n")
        f.write("3. **monthlySales 为估算值**：products/search 返回的 atLeastMonthlySales 字段名称暗示是下限估算值，非精确数字，按销量分组的边界可能不完全准确。\n")
        f.write("4. **product-history 的 recentSales 粒度**：该字段以较粗粒度（千为单位）取整，大部分 ASIN 在观测期内值不变，无法反映日级别波动。\n")
        f.write("5. **单次验证**：本次验证在 2026-03-30 执行，无法判断数据深度是否会随时间增长（即平台是否在持续积累更早的历史数据）。\n\n")

        # 9. 结论
        f.write("---\n\n## 9. 结论\n\n")
        f.write(f"基于对 **{total}** 个跨品类、跨销量梯度的 ASIN 的系统性验证，观察到以下事实：\n\n")
        f.write(f"1. **数据覆盖率**：{len(has_data)}/{total} ({len(has_data)/total*100:.1f}%) 的 ASIN 有历史数据返回，{len(no_data)} ({len(no_data)/total*100:.1f}%) 无任何数据。\n\n")
        f.write(f"2. **实际数据深度**：请求了约15个月的数据（2025-01-01 ~ 2026-03-30），实际最早数据点为 {overall['earliest']}。中位覆盖天数为 {overall['medianCoverageDays']} 天。\n\n")
        f.write(f"3. **数据密度**：每个ASIN平均 {overall['avgDataPoints']} 个数据点，中位数 {overall['medianDataPoints']} 个。\n\n")
        f.write(f"4. **销量与数据密度的关系**：热销品（月销10,000+）中位数据点为 {by_tier.get('A: 10,000+', {}).get('medianDataPoints', 'N/A')}，长尾品（月销<100）中位数据点为 {by_tier.get('D: <100', {}).get('medianDataPoints', 'N/A')}。\n\n")
        f.write(f"5. **品类差异**：不同一级类目之间的数据覆盖水平{'有' if False else '待从数据中判断'}差异。\n\n")
        f.write(f"6. **字段变化情况**：{overall['bsrChangeRate']} 的 ASIN 有 BSR 变化，{overall['priceChangeRate']} 有价格变化，{overall['salesChangeRate']} 有销量变化。\n\n")

    print(f"Report written to {report_path}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "search":
            step1_collect_asins()
        elif cmd == "history":
            step2_collect_history()
        elif cmd == "report":
            generate_report()
        else:
            print(f"Unknown command: {cmd}. Use: search, history, report")
    else:
        print("Usage: python3 collect_history.py [search|history|report]")
        print("  search  - Step 1: Collect ASINs from products/search")
        print("  history - Step 2: Query product-history for all ASINs")
        print("  report  - Step 3: Generate analysis report")
