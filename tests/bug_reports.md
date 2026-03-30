# APIClaw 平台问题反馈

---

## Bug #1: keyword 搜索匹配过于宽泛，聚合接口数据失真风险高

**接口：** `POST /openapi/v2/products/search`，以及受影响的 `price-band-overview`、`price-band-detail`、`brand-overview`、`brand-detail`

**问题描述：** keyword 参数采用宽泛模糊匹配，搜索结果中大量混入与目标品类无关的产品。

`products/search` 返回的是产品列表，每条结果带有标题和 categoryPath，用户可以直接观察到污染并自行过滤，影响相对可控。

**但 `price-band` 和 `brand` 系列接口返回的是聚合统计值（中位价、价格带分布、品牌份额等），污染被隐藏在数字背后，用户无法察觉。** 例如用户看到 "standing desk 中位价 $36.99"，无从判断这个数字实际上混入了 $15 的厨房垫和 $22 的显示器支架。这类隐性失真对定价和品牌分析决策的误导风险远高于列表接口。

**复现步骤：**

```bash
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/search' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"keyword": "standing desk", "marketplace": "US", "page": 1, "pageSize": 5, "sortBy": "atLeastMonthlySales", "sortOrder": "desc"}'
```

**实际返回（前5条）：**

| # | ASIN | 价格 | 类目 | 是否升降桌 |
|---|------|------|------|-----------|
| 1 | B0C2Y3T5LN | $22.99 | Kitchen Rugs | 否 — 厨房防疲劳垫 |
| 2 | B09CYDRFWQ | $14.99 | Comfort Mats | 否 — 防疲劳垫 |
| 3 | B0B41YH9B6 | $109.99 | Home Office Desks | **是** |
| 4 | B0FKH3GMZL | $161.49 | Home Office Desks | **是** |
| 5 | B07Q79ZZJ6 | $21.99 | Monitor Stands | 否 — 显示器支架 |

**经过完整的20条结果逐条验证：**

| 分类 | 数量 | 占比 |
|------|------|------|
| 真正升降桌 | 4 | 20% |
| 非升降桌（厨房垫、跑步机、显示器支架、理线器、塔扇等） | 14 | **70%** |
| 边缘产品（桌上桌/便携桌） | 2 | 10% |

**其他受污染关键词（同样方法验证）：**

| 关键词 | 污染率 |
|--------|--------|
| standing desk | 75% |
| yoga mat | 50% |
| robot vacuum | 50% |
| electric toothbrush | 40%（替换刷头混入） |
| electric kettle | 0%（无污染） |
| portable power station | 0%（无污染） |
| insulated water bottle | 0%（无污染） |

**影响范围：** 实测验证 `price-band` 和 `brand` 系列接口同样受到污染影响（以 "standing desk" 为例，对比无过滤 vs 加 `categoryPath: ["Home & Kitchen", "Furniture", "Home Office Furniture", "Home Office Desks"]`）：

`price-band-overview` 对比：

| 指标 | 无过滤 | 有 categoryPath | 偏差 |
|------|--------|----------------|------|
| sampleMedianPrice | $36.99 | $119.99 | 224% |
| hottestBand | $5-$25 (销量43,300) | $110-$125 (销量13,200) | 完全不同的价格带 |

`brand-overview` 对比：

| 指标 | 无过滤 | 有 categoryPath |
|------|--------|----------------|
| sampleBrandCount | 60 | 33 |
| topBrandSalesRate | 52.0% | 72.7% |
| topAvgPrice | $66.71 | $132.82 |

`brand-detail` Top 5 对比：

| 排名 | 无过滤 | 有 categoryPath |
|------|--------|----------------|
| #1 | StepRite (9.7%, $24.82) — 厨房垫品牌 | ErGear (31.0%, $149.58) — 升降桌品牌 |
| #2 | ErGear (9.2%, $129.82) | SIAGO (6.1%, $139.99) |
| #3 | UREVO (7.2%, $214.75) — 跑步机品牌 | DUMOS (5.9%, $51.85) |
| #4 | KitchenClouds (7.2%, $19.49) — 厨房垫品牌 | Sweetcrispy (5.1%, $72.23) |
| #5 | Veken (3.9%, $117.49) | FLEXISPOT (4.9%, $145.54) |

无过滤时 Top 5 中有 3 个非升降桌品牌（StepRite、UREVO、KitchenClouds），直接导致品牌格局分析失真。

**当前变通方案：** 通过 `categoryPath` 参数过滤可以显著降低污染率。实测加上 `categoryPath: ["Home & Kitchen", "Furniture", "Home Office Furniture", "Home Office Desks"]` 后，standing desk 的污染率从 75% 降至 0%，全部返回结果均为办公桌类产品。

**变通方案的成本：** `categoryPath` 的值需要通过 `categories` 接口逐级下钻获取（使用 `parentCategoryId` 参数），例如找到 "Home Office Desks" 的完整路径需要 4 次调用：

```
POST /openapi/v2/categories  {"marketplace": "US"}
  → 获取一级类目，找到 Home & Kitchen (id=1055398)

POST /openapi/v2/categories  {"parentCategoryId": "1055398"}
  → 获取二级类目，找到 Furniture (id=1063306)

POST /openapi/v2/categories  {"parentCategoryId": "1063306"}
  → 获取三级类目，找到 Home Office Furniture (id=1063312)

POST /openapi/v2/categories  {"parentCategoryId": "1063312"}
  → 获取四级类目，找到 Home Office Desks (id=3733671)
```

这意味着用户每次搜索一个新品类，如果不清楚其类目路径，需要额外 3-4 次 API 调用来定位正确的 categoryPath。对于 API 使用者（尤其是 AI Agent 场景），这增加了显著的使用复杂度和积分消耗。

**建议：**
1. 提升 keyword 搜索的相关性排序，使核心品类产品优先于关联配件/周边产品
2. 或在文档中明确说明"keyword 为宽泛匹配，精确搜索请配合 categoryPath 使用"
3. 考虑在 products/search 中支持 `categoryKeyword` 参数（类似 markets/search），降低用户获取正确 categoryPath 的成本

---

## Bug #2: product-history 接口实际数据深度远小于请求范围

**接口：** `POST /openapi/v2/products/product-history`

**问题描述：** 请求参数 `startDate` 允许设置较早日期（如 2025-06-01），但实际返回数据的时间范围远小于请求范围，且未在响应中说明数据的实际覆盖范围。

**复现步骤：**

```bash
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/product-history' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"asins": ["B09DT48V16"], "startDate": "2025-06-01", "endDate": "2026-03-28", "page": 1, "pageSize": 20}'
```

**预期：** 返回 2025-06-01 至 2026-03-28 期间的历史数据（约10个月）。

**实际返回：**

```
请求范围: 2025-06-01 ~ 2026-03-28 (10个月)
返回记录数: 11
实际数据范围: 2026-02-21 ~ 2026-03-25 (仅约1个月)
```

具体数据点：

| 日期 | 价格 | BSR | 销量 |
|------|------|-----|------|
| 2026-03-25 | $24.67 | 25 | 10000 |
| 2026-03-24 | $24.67 | 25 | 10000 |
| 2026-03-23 | $24.67 | 25 | 10000 |
| 2026-03-22 | $24.67 | 23 | 10000 |
| 2026-03-21 | $24.67 | 21 | 10000 |
| 2026-03-16 | $24.67 | 25 | 10000 |
| 2026-03-10 | $25.99 | 19 | 10000 |
| 2026-03-09 | $25.99 | 15 | 10000 |
| 2026-03-08 | $25.99 | 15 | 10000 |
| 2026-02-20 | $24.67 | 21 | 10000 |
| 2026-02-21 | $24.67 | 21 | 10000 |

**额外问题：** 不同 ASIN 的数据密度差异极大。同一请求范围下，部分 ASIN 有12个数据点，部分仅有1个数据点，无法判断这是因为数据未采集还是产品无变化。

**建议：**
1. 在 API 文档中明确说明历史数据的实际可用深度
2. 在响应中增加 `dataStartDate` / `dataEndDate` 字段，标明实际覆盖的时间范围
3. 如果数据不存在，考虑在响应中说明原因（未采集 vs 产品无变化）

---

## Bug #3: price-band-overview 的 hottestBand/bestOpportunityBand 中三个字段始终无效

**接口：** `POST /openapi/v2/products/price-band-overview`

**问题描述：** 返回结果中 `hottestBand` 和 `bestOpportunityBand` 对象的 `sampleBrandCount` 始终为 `0`，`topBrandSalesRate` 和 `sampleAvgRating` 始终为 `null`。

**复现步骤：**

```bash
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/price-band-overview' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"keyword": "yoga mat", "marketplace": "US"}'
```

**返回结果（hottestBand 部分）：**

```json
{
  "bandIdx": 3,
  "bandLabel": "$15-$20",
  "sampleSkuCount": 36,
  "sampleSkuRate": 0.36,
  "sampleGroupMonthlySales": 85000,
  "sampleSalesRate": 0.357,
  "sampleBrandCount": 0,           // ← 始终为 0
  "topBrandSalesRate": null,       // ← 始终为 null
  "sampleAvgRating": null,         // ← 始终为 null
  "opportunityIndex": 0.992
}
```

**已测试关键词（均同样表现）：** yoga mat、standing desk、robot vacuum、electric kettle、wireless earbuds。

**对比：** `price-band-detail` 接口的相同字段也存在同样问题（sampleBrandCount=0, topBrandSalesRate=null, sampleAvgRating=null），行为一致。

---

## Bug #4: markets/search 返回中多个已声明字段始终为 null

**接口：** `POST /openapi/v2/markets/search`

**问题描述：** 以下字段在 OpenAPI spec 中有定义且出现在响应 JSON 中，但始终返回 `null`，无论查询什么类目。

**始终为 null 的字段：**

| 字段 | 描述 | 实测值 |
|------|------|--------|
| `sampleAvgGrossMargin` | 样本平均毛利率 | 始终 null |
| `sampleNewSkuAvgMonthlySales` | 新品平均月销量 | 始终 null |
| `sampleNewSkuAvgMonthlyRevenue` | 新品平均月收入 | 始终 null |
| `sampleNewSkuAvgRatingCount` | 新品平均评论数 | 始终 null |
| `sampleNewSkuAvgRating` | 新品平均评分 | 始终 null |

**注意：** 与新品相关的 `sampleNewSkuCount` 和 `sampleNewSkuRate` 字段正常返回数据，仅新品的**均值类衍生字段**为 null。

**复现步骤：**

```bash
curl -X POST 'https://api.apiclaw.io/openapi/v2/markets/search' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"categoryKeyword": "Kitchen", "page": 1, "pageSize": 3}'
```

**返回结果（取任一类目）：**

```
Category: Home & Kitchen > Furniture > Bedroom Furniture > Mattresses > Mattresses
  sampleNewSkuCount=11, sampleNewSkuRate=0.11  ← 正常
  sampleAvgGrossMargin: null                    ← 始终 null
  sampleNewSkuAvgMonthlySales: null             ← 始终 null
  sampleNewSkuAvgMonthlyRevenue: null           ← 始终 null
  sampleNewSkuAvgRatingCount: null              ← 始终 null
  sampleNewSkuAvgRating: null                   ← 始终 null
```

**已测试类目关键词：** Kitchen、Pet、Outdoor、Health、Beauty、Garden，涵盖约80个子类目，以上字段在所有类目中均为 null。

**建议：** 如果这些字段的数据暂未支持，建议在文档中标注为"计划中"或从响应中移除，避免用户误以为是查询条件/类目选择问题。

---

## Bug #5: reviews/analyze 的 category 模式始终返回 500 错误

**接口：** `POST /openapi/v2/reviews/analyze`

**问题描述：** 当 `mode` 设置为 `"category"` 时，接口始终返回 500 内部服务器错误，与参数无关。`mode: "asin"` 工作正常。

**复现步骤：**

```bash
curl -X POST 'https://api.apiclaw.io/openapi/v2/reviews/analyze' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"mode": "category", "categoryPath": ["Electronics"], "period": "6m"}'
```

**返回：**

```json
{"message": "Unhandled Internal Server Error"}
```

**已测试参数组合（均返回500）：**

| categoryPath | period | 说明 |
|---|---|---|
| `["Electronics"]` | `6m` | 一级类目 |
| `["Home & Kitchen"]` | `6m` | 不同一级类目 |
| `["Electronics", "Headphones, Earbuds & Accessories"]` | `1m` | 二级类目 + 短周期 |
| `["Electronics", "Headphones, Earbuds & Accessories", "Headphones & Earbuds", "Earbud Headphones"]` | `6m` | 四级类目 |

也尝试了添加 `"marketplace": "US"` 参数，结果相同。

**对照测试：** `mode: "asin"` 正常工作（评论不足时返回 `INSUFFICIENT_REVIEWS` 错误码，属于预期行为，且不扣积分）。

---

## Bug #6: competitor-lookup 的 asin 参数行为与文档描述不符

**接口：** `POST /openapi/v2/products/competitor-lookup`

**问题描述：** 文档描述为"Search competitor products by keyword, brand, ASIN, or category with filters"，但实测 `asin` 参数的行为是**精确查找该ASIN本身**，而非查找其竞品。

**复现步骤：**

```bash
# 只用 asin → 返回1条（该ASIN自身）
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/competitor-lookup' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"asin": "B09DT48V16", "pageSize": 5}'

# asin + keyword → 仍然只返回1条
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/competitor-lookup' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"asin": "B09DT48V16", "keyword": "wireless earbuds", "pageSize": 5}'

# asin + brandName → 仍然只返回1条
curl -X POST 'https://api.apiclaw.io/openapi/v2/products/competitor-lookup' \
  -H 'Authorization: Bearer <API_KEY>' \
  -H 'Content-Type: application/json' \
  -d '{"asin": "B09DT48V16", "brandName": "TAGRY", "pageSize": 5}'
```

**测试结果汇总：**

| 参数组合 | 返回数量 | 结果 |
|---------|---------|------|
| 只用 `asin` | 1 | 只返回该 ASIN 自身 |
| `asin` + `keyword` | 1 | 仍只返回该 ASIN 自身 |
| `asin` + `brandName` | 1 | 仍只返回该 ASIN 自身 |
| 换另一个 ASIN（B0BQPNMXQV） | 1 | 同样只返回自身 |
| 只用 `keyword` | 8164 | 正常返回多条 |
| 只用 `brandName` | 79 | 正常返回该品牌所有产品 |

**额外发现：** 不传 `asin` 时，`competitor-lookup` 的返回结果与 `products/search` 完全一致（同关键词返回相同的 8164 条结果，排序相同），两个接口之间看不出功能差异。

---

*以上问题均在 2026-03-28 使用 API v2 接口实测验证。*
