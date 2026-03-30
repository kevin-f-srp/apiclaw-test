# 亚马逊美国站选品调研分析报告

> **数据来源**: APIClaw API (`POST /openapi/v2/markets/search`)
> **市场**: US (美国站)
> **调研日期**: 2026-03-28
> **数据采样说明**: 各类目数据基于 API 返回的 Top 100 样本（sampleSkuCount=100），非全量数据

---

## 一、调研方法与API调用记录

### 1.1 调用策略

共执行 **10 次** API 调用，覆盖不同关键词、排序方式和筛选条件组合：

| 调用# | categoryKeyword | sortBy | sortOrder | 其他筛选 | 返回total | 有效数据条数 |
|-------|----------------|--------|-----------|---------|----------|------------|
| 1 | Kitchen | sampleAvgMonthlySales | desc | 无 | 2,224 | 20 (物理商品类目) |
| 2 | Pet | sampleNewSkuRate | desc | 无 | 807 | 0 (几乎全是Books/Kindle) |
| 3 | Outdoor | sampleBrandCount | desc | 无 | 3,474 | 0 (几乎全是Books/Kindle) |
| 4 | Health | sampleAvgMonthlyRevenue | desc | 无 | 2,049 | 20 (有效物理商品类目) |
| 5 | Beauty | sampleAvgMonthlyRevenue | desc | 无 | 645 | 20 (有效物理商品类目) |
| 6 | (无) | sampleNewSkuRate | desc | sampleAvgMonthlySalesMin=1000 | 1,531 | 20 (多为Grocery/Food) |
| 7 | (无) | sampleAvgMonthlySales | desc | sampleBrandCountMin=30 | 20,232 | 20 (跨品类) |
| 8 | Garden | sampleAvgMonthlySales | desc | 无 | 936 | 20 (Patio/Garden类目) |
| 9 | (无) | sampleAvgMonthlySales | desc | sampleBrandCountMax=20 | 10,817 | 5 (验证筛选) |
| 10 | (无) | sampleAvgMonthlySales | desc | 无 | 34,526 | 5 (基线对比) |

### 1.2 有效数据获取

从 10 次调用中，去重后共获取 **78 个有效物理商品类目**数据（排除Books、Kindle Store等无销量的媒体类目，以及样本量过小 sampleSkuCount < 10 的类目）。

---

## 二、数据汇总表（所有有效类目）

### 2.1 Home & Kitchen 大类

| 类目路径（末级） | 均价(USD) | 月均销量 | 月均收入(USD) | 品牌数 | 卖家数 | 头部品牌集中度 | 头部卖家集中度 | 新品率 | FBA率 | 亚马逊自营率 | 总SKU数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Shower Curtain Liners | 10.75 | 4,899 | 41,761 | 28 | 25 | 91.3% | 90.6% | 16% | 96% | 4% | 5,451 |
| Container Sets | 22.36 | 4,560 | 102,364 | 50 | 40 | 57.5% | 54.8% | 3% | 69% | 30% | 14,654 |
| Bed Pillows | 39.14 | 4,230 | 170,735 | 44 | 42 | 74.0% | 78.4% | 21% | 83% | 9% | 8,314 |
| Digital Scales | 20.09 | 4,138 | 66,233 | 42 | 38 | 75.1% | 76.8% | 12% | 81% | 18% | 3,209 |
| Parchment (Baking) | 12.05 | 3,910 | 39,003 | 47 | 39 | 71.1% | 70.9% | 1% | 88% | 11% | 4,572 |
| Mattress Protectors | 24.91 | 3,780 | 104,279 | 22 | 20 | 87.6% | 83.3% | 13% | 90% | 9% | 10,148 |
| Shower Caddies | 20.81 | 3,660 | 71,216 | 46 | 52 | 75.1% | 69.9% | 4% | 95% | 2% | 8,053 |
| Thermoses | 26.02 | 3,380 | 95,810 | 16 | 12 | 96.2% | 70.2% | 9% | 21% | 73% | 27,397 |
| Humidifiers | 55.43 | 3,376 | 140,855 | 35 | 30 | 81.9% | 85.2% | 6% | 56% | 40% | 3,704 |
| HEPA Air Purifiers | 115.56 | 2,993 | 324,006 | 37 | 34 | 75.4% | 73.4% | 17% | 60% | 29% | 2,992 |
| Standard Hangers | 19.45 | 2,973 | 56,914 | 37 | 33 | 87.3% | 91.0% | 11% | 68% | 28% | 4,179 |
| Space Saver Bags | 25.21 | 2,970 | 76,188 | 44 | 45 | 72.1% | 73.2% | 10% | 90% | 9% | 4,105 |
| Milk Frothers | 25.15 | 2,854 | 51,713 | 45 | 39 | 80.3% | 69.6% | 11% | 91% | 7% | 3,374 |
| Air Purifier Filters | 34.46 | 2,750 | 88,662 | 32 | 32 | 78.5% | 77.3% | 1% | 67% | 32% | 11,419 |
| Utility Hooks | 9.33 | 2,660 | 24,475 | 48 | 48 | 78.6% | 47.2% | 3% | 59% | 41% | 5,297 |
| Espresso Machine Cleaning | 18.91 | 2,639 | 44,348 | 42 | 43 | 70.6% | 36.4% | 1% | 85% | 11% | 2,422 |
| Manual Can Openers | 13.56 | 2,452 | 32,234 | 53 | 50 | 79.4% | 57.3% | 3% | 76% | 23% | 2,731 |
| Mattress Toppers | 59.53 | 2,440 | 126,992 | 32 | 27 | 87.2% | 88.7% | 19% | 71% | 25% | 8,632 |
| Replacement Pitcher Water Filters | 26.77 | 3,201 | 84,732 | 44 | 39 | 86.5% | 45.7% | 3% | 63% | 37% | 1,578 |

### 2.2 Health & Household 大类

| 类目路径（末级） | 均价(USD) | 月均销量 | 月均收入(USD) | 品牌数 | 卖家数 | 头部品牌集中度 | 头部卖家集中度 | 新品率 | FBA率 | 亚马逊自营率 | 总SKU数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Toilet Paper | 25.62 | 25,180 | 537,840 | 23 | 9 | 96.1% | 53.3% | 0% | 6% | 90% | 2,861 |
| Toothpaste | 14.27 | 20,220 | 277,942 | 26 | 16 | 85.5% | 45.4% | 2% | 21% | 74% | 6,227 |
| Paper Towels | 30.74 | 18,430 | 380,499 | 25 | 20 | 94.4% | 56.1% | 7% | 6% | 67% | 2,570 |
| Magnesium | 22.89 | 16,550 | 390,291 | 60 | 48 | 58.0% | 36.4% | 0% | 73% | 27% | 5,247 |
| Trash Bags | 15.37 | 14,340 | 219,761 | 16 | 12 | 96.2% | 62.7% | 0% | 13% | 85% | 7,388 |
| Liquid Detergent | 17.88 | 12,320 | 206,566 | 21 | 10 | 90.3% | 55.7% | 2% | 17% | 83% | 4,407 |
| Multivitamins | 23.39 | 11,430 | 254,633 | 31 | 16 | 80.8% | 49.4% | 0% | 27% | 71% | 5,037 |
| Creatine | 29.61 | 11,200 | 328,204 | 56 | 42 | 73.1% | 70.7% | 1% | 81% | 19% | 2,343 |
| Electrolyte Replacements | 28.65 | 10,780 | 312,319 | 24 | 23 | 88.6% | 65.9% | 3% | 92% | 8% | 3,411 |
| Stain Removers | 14.98 | 10,480 | 140,200 | 41 | 30 | 87.7% | 42.1% | 0% | 48% | 47% | 2,293 |
| All-Purpose Cleaners | 10.92 | 10,010 | 97,263 | 43 | 18 | 66.7% | 39.0% | 1% | 17% | 78% | 8,702 |
| Collagen | 34.22 | 9,700 | 314,073 | 48 | 39 | 64.4% | 40.7% | 1% | 84% | 16% | 3,828 |
| Dishwasher Detergent | 20.18 | 9,980 | 193,302 | 21 | 18 | 94.2% | 43.3% | 6% | 33% | 64% | 1,339 |
| Toilet Cleaners | 12.05 | 9,140 | 95,264 | 40 | 29 | 86.3% | 53.1% | 4% | 37% | 56% | 1,847 |
| Vitamin D | 16.39 | 8,760 | 133,697 | 37 | 24 | 73.7% | 36.6% | 1% | 44% | 55% | 2,856 |
| Blended Vitamins | 29.06 | 8,840 | 254,121 | 47 | 30 | 57.9% | 38.1% | 0% | 69% | 31% | 17,933 |
| Whey Protein | 49.31 | 6,950 | 326,497 | 22 | 18 | 86.0% | 68.8% | 1% | 41% | 55% | 4,266 |
| Protein Bars | 22.90 | 7,130 | 160,527 | 25 | 10 | 82.9% | 41.7% | 2% | 17% | 73% | 3,208 |
| Acidophilus (Probiotics) | 33.14 | 6,660 | 194,825 | 39 | 36 | 82.4% | 63.0% | 0% | 41% | 50% | 2,055 |
| Probiotics | 35.09 | 6,200 | 217,769 | 46 | 38 | 62.3% | 57.6% | 1% | 63% | 34% | 1,267 |
| Protective Briefs | 35.04 | 6,270 | 227,924 | 11 | 3 | 99.5% | 53.9% | 7% | 4% | 96% | 10,120 |
| Omega-3 | 33.41 | 5,620 | 169,480 | 44 | 35 | 73.5% | 41.4% | 0% | 69% | 30% | 1,784 |
| Protein Ready to Drink | 33.34 | 5,300 | 169,777 | 22 | 4 | 83.4% | 67.2% | 2% | 5% | 92% | 1,136 |
| Power Dental Flossers | 40.42 | 4,080 | 167,900 | 30 | 37 | 86.5% | 76.6% | 3% | 81% | 19% | 2,120 |

### 2.3 Beauty & Personal Care 大类

| 类目路径（末级） | 均价(USD) | 月均销量 | 月均收入(USD) | 品牌数 | 卖家数 | 头部品牌集中度 | 头部卖家集中度 | 新品率 | FBA率 | 亚马逊自营率 | 总SKU数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Face Moisturizers | 19.32 | 17,920 | 341,217 | 48 | 30 | 65.4% | 44.2% | 4% | 43% | 51% | 12,427 |
| Serums | 20.20 | 16,440 | 304,450 | 40 | 29 | 72.2% | 49.9% | 3% | 55% | 45% | 12,039 |
| Body Washes | 12.72 | 14,630 | 183,193 | 34 | 7 | 75.2% | 45.2% | 5% | 7% | 89% | 10,784 |
| Face Washes | 14.81 | 14,410 | 210,319 | 43 | 18 | 80.3% | 53.5% | 0% | 21% | 79% | 6,746 |
| Body Lotions | 12.43 | 13,650 | 168,695 | 29 | 5 | 79.1% | 48.3% | 6% | 4% | 95% | 10,592 |
| Shampoos | 19.93 | 11,170 | 216,056 | 44 | 16 | 55.8% | 54.4% | 4% | 21% | 76% | 15,642 |
| Antiperspirant | 12.73 | 10,050 | 117,709 | 20 | 13 | 91.9% | 51.2% | 2% | 10% | 85% | 3,173 |
| Cloths & Towelettes | 13.94 | 9,300 | 127,642 | 49 | 33 | 73.7% | 54.2% | 8% | 57% | 41% | 3,888 |
| Mascara | 12.86 | 9,400 | 112,255 | 23 | 13 | 88.9% | 47.7% | 5% | 29% | 68% | 5,661 |
| Lip Balms | 9.77 | 8,660 | 80,791 | 32 | 16 | 77.1% | 46.8% | 8% | 21% | 78% | 13,372 |
| Conditioners | 19.03 | 8,160 | 147,802 | 46 | 10 | 59.2% | 49.2% | 4% | 9% | 89% | 11,429 |
| Facial Sunscreens | 28.53 | 7,900 | 226,746 | 35 | 31 | 78.0% | 56.3% | 9% | 34% | 58% | 3,086 |
| Body Creams | 19.96 | 7,630 | 135,335 | 50 | 29 | 64.7% | 46.9% | 3% | 35% | 60% | 7,239 |
| Toners & Astringents | 17.19 | 7,560 | 117,162 | 49 | 37 | 72.8% | 51.6% | 7% | 62% | 32% | 4,171 |
| Deodorant | 16.05 | 6,950 | 105,595 | 33 | 14 | 74.5% | 41.1% | 8% | 34% | 61% | 7,020 |
| Face Masks | 19.06 | 6,380 | 124,403 | 60 | 50 | 74.5% | 67.6% | 14% | 82% | 17% | 10,385 |
| Hair Regrowth | 38.08 | 6,110 | 324,213 | 57 | 60 | 70.9% | 44.8% | 9% | 79% | 15% | 4,881 |
| Shampoo & Conditioner Sets | 24.37 | 6,150 | 140,746 | 54 | 21 | 58.4% | 39.3% | 5% | 29% | 70% | 5,893 |
| Hair Sprays | 17.74 | 6,550 | 111,664 | 34 | 16 | 76.6% | 49.7% | 12% | 18% | 79% | 5,499 |
| Body Oils | 19.18 | 5,890 | 108,324 | 46 | 32 | 63.5% | 44.8% | 6% | 53% | 42% | 13,960 |
| Hair Dryers | 49.79 | 3,114 | 118,041 | 33 | 31 | 87.4% | 62.8% | 5% | 65% | 34% | 3,849 |

### 2.4 Patio, Lawn & Garden 大类

| 类目路径（末级） | 均价(USD) | 月均销量 | 月均收入(USD) | 品牌数 | 卖家数 | 头部品牌集中度 | 头部卖家集中度 | 新品率 | FBA率 | 亚马逊自营率 | 总SKU数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pest Traps | 17.76 | 4,900 | 83,235 | 44 | 42 | 61.6% | 36.5% | 13% | 67% | 27% | 5,070 |
| Fertilizers & Plant Food | 21.30 | 4,400 | 88,504 | 35 | 26 | 72.3% | 52.6% | 9% | 38% | 56% | 9,431 |
| Pest Baits & Lures | 19.03 | 4,197 | 59,817 | 41 | 30 | 85.9% | 50.7% | 5% | 30% | 58% | 1,484 |
| Garden Soil | 18.88 | 3,420 | 53,768 | 33 | 28 | 82.7% | 67.5% | 11% | 52% | 36% | 5,035 |
| Pest Repellent Sprays | 18.38 | 3,020 | 52,138 | 38 | 26 | 73.2% | 40.5% | 3% | 36% | 57% | 1,602 |
| Bird Seed | 23.17 | 2,886 | 55,101 | 20 | 8 | 93.0% | 80.4% | 8% | 13% | 77% | 1,300 |
| Weed Killers | 37.57 | 2,585 | 95,263 | 30 | 24 | 78.5% | 38.5% | 9% | 25% | 50% | 1,573 |
| Flowers (Seeds) | 11.31 | 2,530 | 28,069 | 28 | 27 | 74.3% | 73.2% | 52% | 90% | 6% | 17,801 |
| Garden Hoses | 45.01 | 1,884 | 85,839 | 39 | 39 | 76.6% | 56.1% | 31% | 71% | 24% | 5,177 |
| Vegetable Seeds | 9.29 | 1,760 | 20,069 | 34 | 31 | 67.6% | 69.9% | 23% | 91% | 8% | 10,651 |
| Pool Chlorine | 53.55 | 1,632 | 84,273 | 41 | 37 | 77.3% | 29.2% | 17% | 37% | 25% | 1,733 |
| Flags (Outdoor) | 16.17 | 1,609 | 29,991 | 56 | 57 | 59.3% | 62.5% | 40% | 95% | 0% | 34,272 |
| Bird Feeders | 31.35 | 1,611 | 41,165 | 57 | 51 | 54.1% | 41.7% | 28% | 87% | 12% | 5,259 |
| Doormats | 20.77 | 1,409 | 24,644 | 38 | 37 | 72.9% | 64.4% | 8% | 97% | 2% | 27,403 |
| Herbs (Seeds) | 9.06 | 1,439 | 13,468 | 30 | 29 | 81.7% | 80.6% | 28% | 85% | 11% | 4,226 |
| Pest Repellents (General) | 28.76 | 1,356 | 37,692 | 60 | 59 | 58.7% | 34.7% | 26% | 64% | 25% | 698 |
| Sprayers | 41.44 | 1,346 | 37,666 | 49 | 34 | 80.3% | 59.4% | 27% | 55% | 40% | 2,504 |
| Pest Control Accessories | 23.43 | 1,229 | 24,763 | 54 | 51 | 83.0% | 69.2% | 37% | 74% | 20% | 685 |
| Germination Trays | 24.97 | 1,225 | 25,709 | 49 | 47 | 64.9% | 53.3% | 9% | 93% | 4% | 2,165 |
| Nozzles | 15.29 | 1,298 | 19,532 | 37 | 32 | 80.7% | 60.4% | 10% | 75% | 25% | 3,025 |

### 2.5 Pet Supplies (来自调用#7)

| 类目路径（末级） | 均价(USD) | 月均销量 | 月均收入(USD) | 品牌数 | 卖家数 | 头部品牌集中度 | 头部卖家集中度 | 新品率 | FBA率 | 亚马逊自营率 | 总SKU数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dog Cookies/Biscuits/Snacks | 15.77 | 14,280 | 229,832 | 38 | 9 | 76.1% | 53.9% | 0% | 8% | 88% | 11,281 |

---

## 三、按维度分组展示

### 3.1 按头部品牌销量集中度（topBrandSalesRate）分组

**极高集中度（>90%）-- 头部品牌占据绝大部分销量：**

| 类目 | 头部品牌集中度 | 月均销量 | 品牌数 | 卖家数 |
|------|-------------|---------|--------|--------|
| Protective Briefs | 99.5% | 6,270 | 11 | 3 |
| Trash Bags | 96.2% | 14,340 | 16 | 12 |
| Thermoses | 96.2% | 3,380 | 16 | 12 |
| Toilet Paper | 96.1% | 25,180 | 23 | 9 |
| Paper Towels | 94.4% | 18,430 | 25 | 20 |
| Dishwasher Detergent | 94.2% | 9,980 | 21 | 18 |
| Bird Seed | 93.0% | 2,886 | 20 | 8 |
| Antiperspirant | 91.9% | 10,050 | 20 | 13 |
| Shower Curtain Liners | 91.3% | 4,899 | 28 | 25 |
| Standard Hangers | 91.0% | 2,973 | 37 | 33 |
| Liquid Detergent | 90.3% | 12,320 | 21 | 10 |

**高集中度（75%~90%）：**

| 类目 | 头部品牌集中度 | 月均销量 | 品牌数 | 卖家数 |
|------|-------------|---------|--------|--------|
| Mascara | 88.9% | 9,400 | 23 | 13 |
| Electrolyte Replacements | 88.6% | 10,780 | 24 | 23 |
| Stain Removers | 87.7% | 10,480 | 41 | 30 |
| Mattress Protectors | 87.6% | 3,780 | 22 | 20 |
| Hair Dryers | 87.4% | 3,114 | 33 | 31 |
| Mattress Toppers | 87.2% | 2,440 | 32 | 27 |
| Replacement Pitcher Water Filters | 86.5% | 3,201 | 44 | 39 |
| Power Dental Flossers | 86.5% | 4,080 | 30 | 37 |
| Toilet Cleaners | 86.3% | 9,140 | 40 | 29 |
| Whey Protein | 86.0% | 6,950 | 22 | 18 |
| Pest Baits & Lures | 85.9% | 4,197 | 41 | 30 |
| Toothpaste | 85.5% | 20,220 | 26 | 16 |
| Protein Ready to Drink | 83.4% | 5,300 | 22 | 4 |
| Pest Control Accessories | 83.0% | 1,229 | 54 | 51 |
| Protein Bars | 82.9% | 7,130 | 25 | 10 |
| Garden Soil | 82.7% | 3,420 | 33 | 28 |
| Acidophilus | 82.4% | 6,660 | 39 | 36 |
| Herbs (Seeds) | 81.7% | 1,439 | 30 | 29 |
| Humidifiers | 81.9% | 3,376 | 35 | 30 |
| Multivitamins | 80.8% | 11,430 | 31 | 16 |
| Nozzles | 80.7% | 1,298 | 37 | 32 |
| Face Washes | 80.3% | 14,410 | 43 | 18 |
| Sprayers | 80.3% | 1,346 | 49 | 34 |
| Milk Frothers | 80.3% | 2,854 | 45 | 39 |
| Manual Can Openers | 79.4% | 2,452 | 53 | 50 |
| Body Lotions | 79.1% | 13,650 | 29 | 5 |
| Air Purifier Filters | 78.5% | 2,750 | 32 | 32 |
| Weed Killers | 78.5% | 2,585 | 30 | 24 |
| Utility Hooks | 78.6% | 2,660 | 48 | 48 |
| Facial Sunscreens | 78.0% | 7,900 | 35 | 31 |
| Lip Balms | 77.1% | 8,660 | 32 | 16 |
| Pool Chlorine | 77.3% | 1,632 | 41 | 37 |
| Garden Hoses | 76.6% | 1,884 | 39 | 39 |
| Hair Sprays | 76.6% | 6,550 | 34 | 16 |
| Dog Treats | 76.1% | 14,280 | 38 | 9 |
| HEPA Air Purifiers | 75.4% | 2,993 | 37 | 34 |
| Shower Caddies | 75.1% | 3,660 | 46 | 52 |
| Digital Scales | 75.1% | 4,138 | 42 | 38 |
| Body Washes | 75.2% | 14,630 | 34 | 7 |

**中低集中度（<75%）-- 品牌分散度相对较高：**

| 类目 | 头部品牌集中度 | 月均销量 | 品牌数 | 卖家数 |
|------|-------------|---------|--------|--------|
| Bed Pillows | 74.0% | 4,230 | 44 | 42 |
| Face Masks | 74.5% | 6,380 | 60 | 50 |
| Deodorant | 74.5% | 6,950 | 33 | 14 |
| Flowers (Seeds) | 74.3% | 2,530 | 28 | 27 |
| Omega-3 | 73.5% | 5,620 | 44 | 35 |
| Vitamin D | 73.7% | 8,760 | 37 | 24 |
| Cloths & Towelettes | 73.7% | 9,300 | 49 | 33 |
| Pest Repellent Sprays | 73.2% | 3,020 | 38 | 26 |
| Creatine | 73.1% | 11,200 | 56 | 42 |
| Doormats | 72.9% | 1,409 | 38 | 37 |
| Toners & Astringents | 72.8% | 7,560 | 49 | 37 |
| Fertilizers & Plant Food | 72.3% | 4,400 | 35 | 26 |
| Serums | 72.2% | 16,440 | 40 | 29 |
| Space Saver Bags | 72.1% | 2,970 | 44 | 45 |
| Parchment (Baking) | 71.1% | 3,910 | 47 | 39 |
| Hair Regrowth | 70.9% | 6,110 | 57 | 60 |
| Espresso Machine Cleaning | 70.6% | 2,639 | 42 | 43 |
| Vegetable Seeds | 67.6% | 1,760 | 34 | 31 |
| All-Purpose Cleaners | 66.7% | 10,010 | 43 | 18 |
| Face Moisturizers | 65.4% | 17,920 | 48 | 30 |
| Germination Trays | 64.9% | 1,225 | 49 | 47 |
| Body Creams | 64.7% | 7,630 | 50 | 29 |
| Collagen | 64.4% | 9,700 | 48 | 39 |
| Body Oils | 63.5% | 5,890 | 46 | 32 |
| Probiotics | 62.3% | 6,200 | 46 | 38 |
| Pest Traps | 61.6% | 4,900 | 44 | 42 |
| Conditioners | 59.2% | 8,160 | 46 | 10 |
| Flags (Outdoor) | 59.3% | 1,609 | 56 | 57 |
| Pest Repellents (General) | 58.7% | 1,356 | 60 | 59 |
| Shampoo & Conditioner Sets | 58.4% | 6,150 | 54 | 21 |
| Magnesium | 58.0% | 16,550 | 60 | 48 |
| Blended Vitamins | 57.9% | 8,840 | 47 | 30 |
| Container Sets | 57.5% | 4,560 | 50 | 40 |
| Shampoos | 55.8% | 11,170 | 44 | 16 |
| Bird Feeders | 54.1% | 1,611 | 57 | 51 |

### 3.2 按新品率（sampleNewSkuRate）分组

**高新品率（>= 20%）：**

| 类目 | 新品率 | 月均销量 | 头部品牌集中度 | FBA率 | 总SKU数 |
|------|-------|---------|-------------|------|---------|
| Flowers (Seeds) | 52% | 2,530 | 74.3% | 90% | 17,801 |
| Flags (Outdoor) | 40% | 1,609 | 59.3% | 95% | 34,272 |
| Pest Control Accessories | 37% | 1,229 | 83.0% | 74% | 685 |
| Garden Hoses | 31% | 1,884 | 76.6% | 71% | 5,177 |
| Bird Feeders | 28% | 1,611 | 54.1% | 87% | 5,259 |
| Herbs (Seeds) | 28% | 1,439 | 81.7% | 85% | 4,226 |
| Sprayers | 27% | 1,346 | 80.3% | 55% | 2,504 |
| Pest Repellents (General) | 26% | 1,356 | 58.7% | 64% | 698 |
| Vegetable Seeds | 23% | 1,760 | 67.6% | 91% | 10,651 |
| Bed Pillows | 21% | 4,230 | 74.0% | 83% | 8,314 |

**中等新品率（5%~19%）：**

| 类目 | 新品率 | 月均销量 | 头部品牌集中度 | FBA率 |
|------|-------|---------|-------------|------|
| Mattress Toppers | 19% | 2,440 | 87.2% | 71% |
| HEPA Air Purifiers | 17% | 2,993 | 75.4% | 60% |
| Pool Chlorine | 17% | 1,632 | 77.3% | 37% |
| Shower Curtain Liners | 16% | 4,899 | 91.3% | 96% |
| Face Masks | 14% | 6,380 | 74.5% | 82% |
| Mattress Protectors | 13% | 3,780 | 87.6% | 90% |
| Pest Traps | 13% | 4,900 | 61.6% | 67% |
| Digital Scales | 12% | 4,138 | 75.1% | 81% |
| Hair Sprays | 12% | 6,550 | 76.6% | 18% |
| Standard Hangers | 11% | 2,973 | 87.3% | 68% |
| Garden Soil | 11% | 3,420 | 82.7% | 52% |
| Milk Frothers | 11% | 2,854 | 80.3% | 91% |
| Space Saver Bags | 10% | 2,970 | 72.1% | 90% |
| Nozzles | 10% | 1,298 | 80.7% | 75% |
| Hair Regrowth | 9% | 6,110 | 70.9% | 79% |
| Facial Sunscreens | 9% | 7,900 | 78.0% | 34% |
| Thermoses | 9% | 3,380 | 96.2% | 21% |
| Fertilizers & Plant Food | 9% | 4,400 | 72.3% | 38% |
| Weed Killers | 9% | 2,585 | 78.5% | 25% |
| Germination Trays | 9% | 1,225 | 64.9% | 93% |
| Cloths & Towelettes | 8% | 9,300 | 73.7% | 57% |
| Lip Balms | 8% | 8,660 | 77.1% | 21% |
| Doormats | 8% | 1,409 | 72.9% | 97% |
| Bird Seed | 8% | 2,886 | 93.0% | 13% |
| Deodorant | 8% | 6,950 | 74.5% | 34% |
| Paper Towels | 7% | 18,430 | 94.4% | 6% |
| Protective Briefs | 7% | 6,270 | 99.5% | 4% |
| Toners & Astringents | 7% | 7,560 | 72.8% | 62% |
| Dishwasher Detergent | 6% | 9,980 | 94.2% | 33% |
| Humidifiers | 6% | 3,376 | 81.9% | 56% |
| Body Lotions | 6% | 13,650 | 79.1% | 4% |
| Body Oils | 6% | 5,890 | 63.5% | 53% |
| Shampoo & Conditioner Sets | 5% | 6,150 | 58.4% | 29% |
| Hair Dryers | 5% | 3,114 | 87.4% | 65% |
| Mascara | 5% | 9,400 | 88.9% | 29% |
| Body Washes | 5% | 14,630 | 75.2% | 7% |
| Pest Baits & Lures | 5% | 4,197 | 85.9% | 30% |

**低新品率（<= 4%）：**

| 类目 | 新品率 | 月均销量 | 头部品牌集中度 | FBA率 |
|------|-------|---------|-------------|------|
| Face Moisturizers | 4% | 17,920 | 65.4% | 43% |
| Shampoos | 4% | 11,170 | 55.8% | 21% |
| Toilet Cleaners | 4% | 9,140 | 86.3% | 37% |
| Conditioners | 4% | 8,160 | 59.2% | 9% |
| Shower Caddies | 4% | 3,660 | 75.1% | 95% |
| Container Sets | 3% | 4,560 | 57.5% | 69% |
| Serums | 3% | 16,440 | 72.2% | 55% |
| Body Creams | 3% | 7,630 | 64.7% | 35% |
| Utility Hooks | 3% | 2,660 | 78.6% | 59% |
| Manual Can Openers | 3% | 2,452 | 79.4% | 76% |
| Power Dental Flossers | 3% | 4,080 | 86.5% | 81% |
| Electrolyte Replacements | 3% | 10,780 | 88.6% | 92% |
| Replacement Pitcher Water Filters | 3% | 3,201 | 86.5% | 63% |
| Pest Repellent Sprays | 3% | 3,020 | 73.2% | 36% |
| Toothpaste | 2% | 20,220 | 85.5% | 21% |
| Antiperspirant | 2% | 10,050 | 91.9% | 10% |
| Liquid Detergent | 2% | 12,320 | 90.3% | 17% |
| Protein Bars | 2% | 7,130 | 82.9% | 17% |
| Protein Ready to Drink | 2% | 5,300 | 83.4% | 5% |
| Creatine | 1% | 11,200 | 73.1% | 81% |
| Collagen | 1% | 9,700 | 64.4% | 84% |
| Vitamin D | 1% | 8,760 | 73.7% | 44% |
| Air Purifier Filters | 1% | 2,750 | 78.5% | 67% |
| Parchment (Baking) | 1% | 3,910 | 71.1% | 88% |
| Probiotics | 1% | 6,200 | 62.3% | 63% |
| Espresso Machine Cleaning | 1% | 2,639 | 70.6% | 85% |
| Whey Protein | 1% | 6,950 | 86.0% | 41% |
| All-Purpose Cleaners | 1% | 10,010 | 66.7% | 17% |
| Dog Treats | 0% | 14,280 | 76.1% | 8% |
| Magnesium | 0% | 16,550 | 58.0% | 73% |
| Multivitamins | 0% | 11,430 | 80.8% | 27% |
| Face Washes | 0% | 14,410 | 80.3% | 21% |
| Stain Removers | 0% | 10,480 | 87.7% | 48% |
| Blended Vitamins | 0% | 8,840 | 57.9% | 69% |
| Trash Bags | 0% | 14,340 | 96.2% | 13% |
| Toilet Paper | 0% | 25,180 | 96.1% | 6% |
| Omega-3 | 0% | 5,620 | 73.5% | 69% |
| Acidophilus | 0% | 6,660 | 82.4% | 41% |

### 3.3 按月均销量（sampleAvgMonthlySales）分组

**超高需求（月均销量 > 10,000）：**

| 类目 | 月均销量 | 月均收入(USD) | 均价(USD) | 头部品牌集中度 | 新品率 | 亚马逊自营率 |
|------|---------|-------------|---------|-------------|------|------------|
| Toilet Paper | 25,180 | 537,840 | 25.62 | 96.1% | 0% | 90% |
| Toothpaste | 20,220 | 277,942 | 14.27 | 85.5% | 2% | 74% |
| Paper Towels | 18,430 | 380,499 | 30.74 | 94.4% | 7% | 67% |
| Face Moisturizers | 17,920 | 341,217 | 19.32 | 65.4% | 4% | 51% |
| Magnesium | 16,550 | 390,291 | 22.89 | 58.0% | 0% | 27% |
| Serums | 16,440 | 304,450 | 20.20 | 72.2% | 3% | 45% |
| Body Washes | 14,630 | 183,193 | 12.72 | 75.2% | 5% | 89% |
| Face Washes | 14,410 | 210,319 | 14.81 | 80.3% | 0% | 79% |
| Trash Bags | 14,340 | 219,761 | 15.37 | 96.2% | 0% | 85% |
| Dog Treats | 14,280 | 229,832 | 15.77 | 76.1% | 0% | 88% |
| Body Lotions | 13,650 | 168,695 | 12.43 | 79.1% | 6% | 95% |
| Liquid Detergent | 12,320 | 206,566 | 17.88 | 90.3% | 2% | 83% |
| Multivitamins | 11,430 | 254,633 | 23.39 | 80.8% | 0% | 71% |
| Creatine | 11,200 | 328,204 | 29.61 | 73.1% | 1% | 19% |
| Shampoos | 11,170 | 216,056 | 19.93 | 55.8% | 4% | 76% |
| Electrolyte Replacements | 10,780 | 312,319 | 28.65 | 88.6% | 3% | 8% |
| Stain Removers | 10,480 | 140,200 | 14.98 | 87.7% | 0% | 47% |
| Antiperspirant | 10,050 | 117,709 | 12.73 | 91.9% | 2% | 85% |
| All-Purpose Cleaners | 10,010 | 97,263 | 10.92 | 66.7% | 1% | 78% |

**高需求（月均销量 5,000~10,000）：**

| 类目 | 月均销量 | 月均收入(USD) | 均价(USD) | 头部品牌集中度 | 新品率 |
|------|---------|-------------|---------|-------------|------|
| Dishwasher Detergent | 9,980 | 193,302 | 20.18 | 94.2% | 6% |
| Collagen | 9,700 | 314,073 | 34.22 | 64.4% | 1% |
| Mascara | 9,400 | 112,255 | 12.86 | 88.9% | 5% |
| Cloths & Towelettes | 9,300 | 127,642 | 13.94 | 73.7% | 8% |
| Toilet Cleaners | 9,140 | 95,264 | 12.05 | 86.3% | 4% |
| Blended Vitamins | 8,840 | 254,121 | 29.06 | 57.9% | 0% |
| Vitamin D | 8,760 | 133,697 | 16.39 | 73.7% | 1% |
| Lip Balms | 8,660 | 80,791 | 9.77 | 77.1% | 8% |
| Conditioners | 8,160 | 147,802 | 19.03 | 59.2% | 4% |
| Facial Sunscreens | 7,900 | 226,746 | 28.53 | 78.0% | 9% |
| Body Creams | 7,630 | 135,335 | 19.96 | 64.7% | 3% |
| Toners & Astringents | 7,560 | 117,162 | 17.19 | 72.8% | 7% |
| Protein Bars | 7,130 | 160,527 | 22.90 | 82.9% | 2% |
| Whey Protein | 6,950 | 326,497 | 49.31 | 86.0% | 1% |
| Deodorant | 6,950 | 105,595 | 16.05 | 74.5% | 8% |
| Acidophilus | 6,660 | 194,825 | 33.14 | 82.4% | 0% |
| Hair Sprays | 6,550 | 111,664 | 17.74 | 76.6% | 12% |
| Face Masks | 6,380 | 124,403 | 19.06 | 74.5% | 14% |
| Protective Briefs | 6,270 | 227,924 | 35.04 | 99.5% | 7% |
| Probiotics | 6,200 | 217,769 | 35.09 | 62.3% | 1% |
| Shampoo & Conditioner Sets | 6,150 | 140,746 | 24.37 | 58.4% | 5% |
| Hair Regrowth | 6,110 | 324,213 | 38.08 | 70.9% | 9% |
| Body Oils | 5,890 | 108,324 | 19.18 | 63.5% | 6% |
| Omega-3 | 5,620 | 169,480 | 33.41 | 73.5% | 0% |
| Protein Ready to Drink | 5,300 | 169,777 | 33.34 | 83.4% | 2% |

---

## 四、接口能力评估

### 4.1 categoryKeyword 参数

| 测试 | 结果 | 说明 |
|------|------|------|
| keyword="Kitchen" | 有效(2,224条) | 匹配类目路径中包含"Kitchen"的所有类目，如"Home & Kitchen"、"Kitchen & Dining"等 |
| keyword="Health" | 有效(2,049条) | 匹配"Health & Household"等 |
| keyword="Beauty" | 有效(645条) | 匹配"Beauty & Personal Care"等 |
| keyword="Garden" | 有效(936条) | 匹配"Patio, Lawn & Garden"等 |
| keyword="Pet" | **有误导性**(807条) | 大量匹配Books > Pets & Animal Care等书籍类目，月销=0，实际物理商品极少 |
| keyword="Outdoor" | **有误导性**(3,474条) | 大量匹配Books/Kindle Store中"Sports & Outdoors"书籍类目，月销=0 |

**结论**: categoryKeyword 对类目路径做模糊匹配，会匹配到 Books 和 Kindle Store 等媒体类目。要获取实体商品类目（如 Pet Supplies），需要使用更精确的关键词或结合其他筛选条件（如 sampleAvgMonthlySalesMin）来过滤无效数据。

### 4.2 sortBy 参数

| 测试 | 结果 |
|------|------|
| sortBy=sampleAvgMonthlySales, desc | 有效 -- 按月均销量降序排列 |
| sortBy=sampleAvgMonthlyRevenue, desc | 有效 -- 按月均收入降序排列 |
| sortBy=sampleNewSkuRate, desc | 有效 -- 但返回大量新品率=100%的Books类目（因为书籍类目被标记为全"新品"） |
| sortBy=sampleBrandCount, desc | 有效 -- 但返回大量Books/Kindle类目（这些类目品牌数极高，因为每个出版商算一个"品牌"） |

**结论**: sortBy 参数确实有效，但按 sampleNewSkuRate 和 sampleBrandCount 排序时，Books/Kindle 类目会大量排在前面，实际可用性受限。

### 4.3 筛选参数

| 参数 | 测试结果 |
|------|---------|
| sampleAvgMonthlySalesMin=1000 | **有效** -- 总结果从34,526降至1,531，可有效过滤无销量类目 |
| sampleBrandCountMin=30 | **有效** -- 总结果从34,526降至20,232 |
| sampleBrandCountMax=20 | **有效** -- 总结果降至10,817，返回数据中品牌数均<=20 |

**结论**: 筛选参数功能正常且有效。

### 4.4 关于 sampleNewSkuAvgMonthlySales 字段

在所有返回数据中，此字段均为 **null**。这意味着 API 无法提供新品的平均月销量数据。同样为 null 的字段还有：sampleNewSkuAvgRatingCount、sampleNewSkuAvgRating、sampleNewSkuAvgMonthlyRevenue、sampleAvgGrossMargin。

---

## 五、数据局限性说明

1. **样本偏差**: 每个类目仅采样 Top 100 SKU（sampleSkuCount=100），数据反映的是头部产品的情况，不代表全类目整体水平。长尾产品的表现不在样本范围内。

2. **新品数据缺失**: sampleNewSkuAvgMonthlySales（新品平均月销量）字段始终返回 null，无法评估新品实际销售表现。仅有 sampleNewSkuRate（新品占比）和 sampleNewSkuAvgPrice（新品均价）可用。

3. **类目覆盖不完整**: 受限于 API 调用次数和每页返回 20 条的限制，本次调研仅覆盖约 78 个有效类目。API 返回的 total=34,526 个类目中，绝大部分未被采集。

4. **时间维度缺失**: API 返回的数据为某一时间点的快照，无法观察趋势变化（如季节性波动、增长/下降趋势）。

5. **categoryKeyword 的局限性**: 关键词搜索会匹配 Books 和 Kindle Store 等媒体类目，这些类目中 sampleAvgMonthlySales 普遍为 0，品牌数异常高（因出版商被计为品牌），新品率为 100%（因书籍被标记为"新品"）。需手动过滤或使用 sampleAvgMonthlySalesMin 筛选。

6. **"头部"定义不明**: topBrandSalesRate 和 topSellerSalesRate 中的"头部"具体指 Top 几个品牌/卖家，API 文档未明确说明，可能是 Top 10。

7. **毛利率不可用**: sampleAvgGrossMargin 字段全部返回 null，无法从 API 获取利润相关数据。

---

## 六、基于数据的事实性结论

### 6.1 关于品牌集中度的事实

- **日用消耗品类目品牌集中度最高**: Toilet Paper (96.1%)、Trash Bags (96.2%)、Paper Towels (94.4%)、Liquid Detergent (90.3%) 等日常消耗品类目中，头部品牌占据 90% 以上的销量。这些类目同时具有极高的亚马逊自营率（67%~90%）。
- **保健品类目品牌集中度相对分散**: Magnesium (58.0%)、Blended Vitamins (57.9%)、Collagen (64.4%)、Probiotics (62.3%) 等保健品子类目的品牌集中度低于 65%，且品牌数较多（46~60个）。
- **美妆护肤类目中等偏低**: Face Moisturizers (65.4%)、Shampoos (55.8%)、Body Creams (64.7%)、Body Oils (63.5%) 等类目品牌集中度在 55%~65% 之间。

### 6.2 关于新品率的事实

- **Garden/Outdoor 类目新品率最高**: Flowers Seeds (52%)、Flags (40%)、Garden Hoses (31%)、Bird Feeders (28%)、Herbs Seeds (28%) 等园艺/户外类目新品率显著高于其他品类。
- **日用消耗品新品率最低**: Toilet Paper、Trash Bags、Magnesium、Multivitamins、Face Washes、Stain Removers 等类目新品率为 0%，意味着样本 Top 100 SKU 中无新品。
- **新品率高的类目往往月均销量较低**: 新品率 >= 20% 的类目中，月均销量最高的是 Flowers Seeds (2,530)，多数在 1,200~1,900 之间。而新品率 <= 4% 的类目中，月均销量超过 10,000 的有 12 个。

### 6.3 关于需求量和价格的事实

- **最高样本月均收入类目**: Toilet Paper ($537,840)、Magnesium ($390,291)、Paper Towels ($380,499)、Face Moisturizers ($341,217)、Creatine ($328,204)、Whey Protein ($326,497)、Hair Regrowth ($324,213)。
- **高客单价类目**: HEPA Air Purifiers ($115.56)、Mattress Toppers ($59.53)、Humidifiers ($55.43)、Pool Chlorine ($53.55)、Whey Protein ($49.31)、Hair Dryers ($49.79)、Garden Hoses ($45.01)。
- **亚马逊自营率与FBA率呈负相关**: 亚马逊自营率高的类目（如 Toilet Paper 90%、Body Lotions 95%、Dog Treats 88%），FBA 率普遍很低（4%~8%）。FBA 率高的类目（如 Shower Caddies 95%、Doormats 97%、Shower Curtain Liners 96%），亚马逊自营率则很低（0%~4%）。

### 6.4 关于卖家集中度的事实

- **高卖家集中度 + 高品牌集中度**（双高类目）: Standard Hangers (91.0%/87.3%)、Shower Curtain Liners (90.6%/91.3%)、Mattress Toppers (88.7%/87.2%)、Humidifiers (85.2%/81.9%)、Mattress Protectors (83.3%/87.6%)。
- **高品牌集中度 + 低卖家集中度**（品牌强但卖家分散）: Toilet Paper (53.3%/96.1%)、Trash Bags (62.7%/96.2%)、Replacement Pitcher Water Filters (45.7%/86.5%)、Espresso Machine Cleaning (36.4%/70.6%)。这些类目中品牌方可能未独占分销渠道。
- **低品牌集中度 + 低卖家集中度**（双低类目）: Pest Traps (36.5%/61.6%)、Pest Repellents General (34.7%/58.7%)、Blended Vitamins (38.1%/57.9%)、Magnesium (36.4%/58.0%)、All-Purpose Cleaners (39.0%/66.7%)。

---

*本报告所有数据均来源于 APIClaw API `POST /openapi/v2/markets/search` 接口，市场为 US，数据为 API 返回的基于 Top 100 样本的统计值。报告仅呈现数据事实，不做主观的"推荐"或"蓝海/红海"判断。读者应结合自身业务情况、供应链能力、资金规模等因素自行评估各类目的进入可行性。*
