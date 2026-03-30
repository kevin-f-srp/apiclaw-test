# APIClaw product-history 数据覆盖水平验证报告

**验证日期**：2026-03-30
**API版本**：/openapi/v2/products/product-history
**请求时间范围**：2025-01-01 ~ 2026-03-30（约15个月）
**采样总量**：5001 个 ASIN

---

## 1. 采样方法

### 1.1 采样维度

从三个维度交叉采样，覆盖真实使用场景：

- **品类多样性**：Electronics、Home & Kitchen、Health & Household、Sports & Outdoors、Beauty & Personal Care、Pet Supplies、Toys & Games、Tools & Home Improvement、Automotive 共9个大类
- **销量梯度**：通过 sortBy=atLeastMonthlySales 的升序/降序分别获取热销品和长尾品
- **上架时间**：通过 listingDate 字段区分老品/中期/新品（注：listingDate 的准确定义未在API文档中说明）

### 1.2 采样来源

使用 `products/search` 接口，共执行以下采样计划：

| 品类 | 关键词 | 排序 | 页数 | 说明 |
|------|--------|------|------|------|
| Electronics > Headphones, Earbuds & Accessories | bluetooth earbuds | atLeastMonthlySales desc | 15 | Electronics/耳机/热销 |
| Electronics > Headphones, Earbuds & Accessories | bluetooth earbuds | atLeastMonthlySales asc | 10 | Electronics/耳机/长尾 |
| Electronics > Cell Phones & Accessories | phone charger | atLeastMonthlySales desc | 10 | Electronics/手机配件/热销 |
| Electronics > Cell Phones & Accessories | phone charger | atLeastMonthlySales asc | 5 | Electronics/手机配件/长尾 |
| Electronics > Computers & Accessories | laptop | atLeastMonthlySales desc | 10 | Electronics/电脑/热销 |
| Electronics | usb cable | atLeastMonthlySales desc | 8 | Electronics/USB线/热销 |
| Electronics | usb cable | bsr asc | 5 | Electronics/USB线/BSR低 |
| Home & Kitchen > Kitchen & Dining | kitchen knife | atLeastMonthlySales desc | 15 | Home/厨刀/热销 |
| Home & Kitchen > Kitchen & Dining | kitchen knife | atLeastMonthlySales asc | 10 | Home/厨刀/长尾 |
| Home & Kitchen > Bedding | bedding | atLeastMonthlySales desc | 15 | Home/床品/热销 |
| Home & Kitchen > Bedding | bedding | atLeastMonthlySales asc | 8 | Home/床品/长尾 |
| Home & Kitchen > Vacuums & Floor Care | vacuum | atLeastMonthlySales desc | 10 | Home/吸尘器/热销 |
| Home & Kitchen | candle | atLeastMonthlySales desc | 8 | Home/蜡烛/热销 |
| Health & Household | vitamins | atLeastMonthlySales desc | 15 | Health/维生素/热销 |
| Health & Household | vitamins | atLeastMonthlySales asc | 10 | Health/维生素/长尾 |
| Health & Household | protein powder | atLeastMonthlySales desc | 10 | Health/蛋白粉/热销 |
| Health & Household | toothpaste | atLeastMonthlySales desc | 8 | Health/牙膏/热销 |
| Sports & Outdoors | yoga mat | atLeastMonthlySales desc | 10 | Sports/瑜伽垫/热销 |
| Sports & Outdoors | yoga mat | atLeastMonthlySales asc | 8 | Sports/瑜伽垫/长尾 |
| Sports & Outdoors | resistance bands | atLeastMonthlySales desc | 10 | Sports/弹力带/热销 |
| Sports & Outdoors | water bottle | atLeastMonthlySales desc | 10 | Sports/水壶/热销 |
| Beauty & Personal Care | shampoo | atLeastMonthlySales desc | 10 | Beauty/洗发水/热销 |
| Beauty & Personal Care | shampoo | atLeastMonthlySales asc | 5 | Beauty/洗发水/长尾 |
| Beauty & Personal Care | sunscreen | atLeastMonthlySales desc | 8 | Beauty/防晒/热销 |
| Pet Supplies > Dogs > Food | dog food | atLeastMonthlySales desc | 10 | Pet/狗粮/热销 |
| Pet Supplies > Cats | cat litter | atLeastMonthlySales desc | 8 | Pet/猫砂/热销 |
| Toys & Games | lego | atLeastMonthlySales desc | 10 | Toys/乐高/热销 |
| Toys & Games | puzzle | atLeastMonthlySales desc | 8 | Toys/拼图/热销 |
| Tools & Home Improvement | drill | atLeastMonthlySales desc | 8 | Tools/电钻/热销 |
| Automotive | car phone mount | atLeastMonthlySales desc | 8 | Auto/车载手机架/热销 |

每页20条，去重后共获取 **5001** 个唯一 ASIN。

### 1.3 product-history 查询方式

- 统一查询范围：startDate=2025-01-01, endDate=2026-03-30（约15个月）
- 每批最多10个ASIN，共分约 501 批
- 每批翻页获取全部数据（pageSize=20）

---

## 2. 采样分布

### 2.1 按一级类目

| 一级类目 | ASIN数 | 占比 |
|---------|--------|------|
| Home & Kitchen | 1320 | 26.4% |
| Electronics | 931 | 18.6% |
| Health & Household | 852 | 17.0% |
| Sports & Outdoors | 759 | 15.2% |
| Beauty & Personal Care | 460 | 9.2% |
| Pet Supplies | 360 | 7.2% |
| Toys & Games | 319 | 6.4% |

### 2.2 按销量梯度

| 销量梯度 | ASIN数 | 占比 |
|---------|--------|------|
| A: 10,000+ | 691 | 13.8% |
| B: 1,000-9,999 | 2824 | 56.5% |
| C: 100-999 | 444 | 8.9% |
| D: <100 | 1042 | 20.8% |

### 2.3 按上架时间

| 上架时间 | ASIN数 | 占比 |
|---------|--------|------|
| 中期(2023-2024) | 2314 | 46.3% |
| 新品(2025后) | 870 | 17.4% |
| 老品(2023前) | 1817 | 36.3% |

---

## 3. 整体统计

| 指标 | 值 |
|------|----|
| 采样 ASIN 总数 | 5001 |
| 有数据返回的 ASIN | 4949 (99.0%) |
| 无数据返回的 ASIN | 52 (1.0%) |
| 数据点总数 | 28896 |
| 请求时间范围 | 2025-01-01 ~ 2026-03-30（约15个月） |
| 实际最早数据点 | 2026-01-29 |
| 实际最新数据点 | 2026-03-29 |
| 每ASIN数据点 — 平均 | 5.8 |
| 每ASIN数据点 — 中位数 | 4 |
| 每ASIN数据点 — P25/P75 | 3 / 10 |
| 每ASIN数据点 — 最大值 | 19 |
| 覆盖天数 — 平均 | 37.9 |
| 覆盖天数 — 中位数 | 40 |
| 有价格变化的 ASIN | 56.2% |
| 有BSR变化的 ASIN | 92.3% |
| 有销量变化的 ASIN | 50.0% |

---

## 4. 按销量梯度分组

| 销量梯度 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | P25/P75 | 平均覆盖天数 | 中位覆盖天数 | 价格变化率 | BSR变化率 | 销量变化率 |
|---------|--------|-----------|-----------|-----------|---------|-------------|-------------|-----------|----------|----------|
| A: 10,000+ | 691 | 0.0% | 7.4 | 9 | 3/11 | 38.7 | 41 | 54.6% | 94.2% | 38.5% |
| B: 1,000-9,999 | 2824 | 1.8% | 6.1 | 4 | 3/10 | 37.9 | 40 | 60.1% | 92.0% | 63.1% |
| C: 100-999 | 444 | 0.0% | 6.1 | 5 | 3/10 | 37.5 | 39 | 58.3% | 89.4% | 71.8% |
| D: <100 | 1042 | 0.0% | 3.8 | 3 | 3/4 | 37.8 | 38 | 45.7% | 93.3% | 12.5% |

---

## 5. 按一级类目分组

| 一级类目 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | 平均覆盖天数 | 中位覆盖天数 | 最早数据 | 最新数据 |
|---------|--------|-----------|-----------|-----------|-------------|-------------|---------|--------|
| Home & Kitchen | 1320 | 0.0% | 5.9 | 4 | 40.0 | 41 | 2026-01-29 | 2026-03-29 |
| Electronics | 931 | 0.0% | 6.1 | 4 | 36.0 | 38 | 2026-01-29 | 2026-03-29 |
| Health & Household | 852 | 0.0% | 6.7 | 7 | 37.8 | 41 | 2026-01-29 | 2026-03-29 |
| Sports & Outdoors | 759 | 6.9% | 5.4 | 4 | 38.6 | 40 | 2026-01-29 | 2026-03-29 |
| Beauty & Personal Care | 460 | 0.0% | 3.4 | 3 | 33.1 | 33 | 2026-01-29 | 2026-03-29 |
| Pet Supplies | 360 | 0.0% | 4.6 | 4 | 40.2 | 40 | 2026-01-29 | 2026-03-29 |
| Toys & Games | 319 | 0.0% | 7.5 | 9 | 38.6 | 41 | 2026-01-29 | 2026-03-29 |

---

## 6. 按上架时间分组

| 上架时间 | ASIN数 | 无数据占比 | 平均数据点 | 中位数据点 | 平均覆盖天数 | 价格变化率 | BSR变化率 | 销量变化率 |
|---------|--------|-----------|-----------|-----------|-------------|-----------|----------|----------|
| 中期(2023-2024) | 2314 | 1.4% | 5.5 | 4 | 38.2 | 59.6% | 93.7% | 53.7% |
| 新品(2025后) | 870 | 0.2% | 5.7 | 4 | 33.4 | 58.3% | 84.7% | 55.5% |
| 老品(2023前) | 1817 | 0.9% | 6.1 | 4 | 39.8 | 50.8% | 94.2% | 42.5% |

---

## 7. 数据深度分布

### 7.1 数据点数量分布

| 数据点数量 | ASIN数 | 占比 |
|-----------|--------|------|
| 0 | 52 | 1.0% |
| 1-2 | 595 | 11.9% |
| 3-5 | 2386 | 47.7% |
| 6-10 | 1227 | 24.5% |
| 11-15 | 734 | 14.7% |
| 16+ | 7 | 0.1% |

### 7.2 覆盖天数分布（仅有数据的ASIN）

| 覆盖天数 | ASIN数 | 占比 |
|---------|--------|------|
| 0（仅1个数据点） | 138 | 2.8% |
| 1-14天 | 79 | 1.6% |
| 15-30天 | 526 | 10.6% |
| 31-45天 | 2964 | 59.9% |
| 46-60天 | 1242 | 25.1% |
| 60天以上 | 0 | 0.0% |

---

## 8. 数据局限性说明

1. **采样偏差**：ASIN通过 products/search 的 keyword 搜索获取，无法覆盖全站所有品类。采样集中在有搜索量的品类。
2. **listingDate 定义不明**：API文档未说明 listingDate 的准确含义（首次上架日期 vs 首次被采集日期），按上架时间分组的结论需谨慎解读。
3. **monthlySales 为估算值**：products/search 返回的 atLeastMonthlySales 字段名称暗示是下限估算值，非精确数字，按销量分组的边界可能不完全准确。
4. **product-history 的 recentSales 粒度**：该字段以较粗粒度（千为单位）取整，大部分 ASIN 在观测期内值不变，无法反映日级别波动。
5. **单次验证**：本次验证在 2026-03-30 执行，无法判断数据深度是否会随时间增长（即平台是否在持续积累更早的历史数据）。

---

## 9. 结论

基于对 **5001** 个跨品类、跨销量梯度的 ASIN 的系统性验证，观察到以下事实：

1. **数据覆盖率**：4949/5001 (99.0%) 的 ASIN 有历史数据返回，52 (1.0%) 无任何数据。

2. **实际数据深度**：请求了约15个月的数据（2025-01-01 ~ 2026-03-30），实际最早数据点为 2026-01-29。中位覆盖天数为 40 天。

3. **数据密度**：每个ASIN平均 5.8 个数据点，中位数 4 个。

4. **销量与数据密度的关系**：热销品（月销10,000+）中位数据点为 9，长尾品（月销<100）中位数据点为 3。

5. **品类差异**：各品类中位覆盖天数在 33-41 天之间，差异不大。中位数据点方面，Toys & Games（9）和 Health & Household（7）略高于 Beauty & Personal Care（3）和 Pet Supplies（4）。Sports & Outdoors 是唯一存在无数据 ASIN 的品类（6.9%），其余品类覆盖率接近 100%。

6. **字段变化情况**：92.3% 的 ASIN 有 BSR 变化，56.2% 有价格变化，50.0% 有销量变化。

