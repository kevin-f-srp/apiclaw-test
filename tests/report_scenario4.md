# 亚马逊品牌分析报告

**分析品类：** Electric Toothbrush（电动牙刷） vs. Resistance Bands（弹力带）
**数据来源：** APIClaw API (`brand-overview` / `brand-detail` / `products/search`)
**数据日期：** 2026-03-28
**市场站点：** US

---

## 一、数据质量验证

### 1.1 Electric Toothbrush 搜索结果抽样

通过 `products/search` 接口抽取前 10 条结果进行验证：

| # | ASIN | 品牌 | 商品标题（摘要） | 品类路径 | 是否目标品类 |
|---|------|------|------------------|----------|-------------|
| 1 | B072YVWBXH | Aquasonic | Black Series Ultra Whitening Toothbrush | Health > Oral Care > Powered Toothbrushes > Ultrasonic | 是（电动牙刷） |
| 2 | B00RCK2JCI | GENKENT | Replacement Toothbrush Heads Compatible with Oral B | Health > Oral Care > Toothbrush Replacement Heads | 否（替换刷头） |
| 3 | B01AKGRTUM | Oral-B | Pro 1000 Rechargeable Electric Toothbrush | Health > Oral Care > Powered Toothbrushes > Rotating | 是（电动牙刷） |
| 4 | B078BF27BF | Philips Sonicare | C2 Plaque Control Replacement Heads | Health > Oral Care > Toothbrush Replacement Heads | 否（替换刷头） |
| 5 | B0FKB289VY | COSLUS | Sonic Electric Toothbrush for Adults | Health > Oral Care > Powered Toothbrushes > Sonic | 是（电动牙刷） |
| 6 | B00LVUSVU4 | Oral-B | Cross Action Replacement Brush Heads | Health > Oral Care > Toothbrush Replacement Heads | 否（替换刷头） |
| 7 | B09LD8T445 | Philips Sonicare | 4100 Series Electric Toothbrush | Health > Oral Care > Powered Toothbrushes > Sonic | 是（电动牙刷） |
| 8 | B003UKM9CO | Oral-B | Pro 1000 Rechargeable Electric Toothbrush, White | Health > Oral Care > Powered Toothbrushes > Rotating | 是（电动牙刷） |
| 9 | B071VNC4TL | Philips Sonicare | C3 Two-in-One Replacement Heads | Health > Oral Care > Toothbrush Replacement Heads | 否（替换刷头） |
| 10 | B07XF8NT4C | Oral-B | Pro 1000 Rechargeable Electric Toothbrush, Pink | Health > Oral Care > Powered Toothbrushes > Rotating | 是（电动牙刷） |

**验证结论：** 前10条结果中，6条为电动牙刷本体，4条为替换刷头配件。关键词"electric toothbrush"存在品类污染，搜索结果混入了刷头配件类目（Toothbrush Replacement Heads）。这意味着 brand-detail 返回的品牌数据中，部分品牌的 SKU 和销量可能包含刷头配件的数据，而非纯电动牙刷主机。

### 1.2 Resistance Bands 搜索结果抽样

通过 `products/search` 接口抽取前 2 条结果进行验证：

| # | ASIN | 品牌 | 商品标题（摘要） | 品类路径 | 是否目标品类 |
|---|------|------|------------------|----------|-------------|
| 1 | B01AVDVHTI | Fit Simplify | Resistance Loop Exercise Bands, Set of 5 | Sports > Exercise & Fitness > Resistance Bands | 是（弹力带） |
| 2 | B0C5M1YDKQ | lianjindun | 5 Pcs Professional Resistance Bands, Latex-Free | Sports > Exercise & Fitness > Resistance Bands | 是（弹力带） |

**验证结论：** 抽样结果均为目标品类（Resistance Bands），品类路径一致，无明显关键词污染。

---

## 二、品类A：Electric Toothbrush 品牌数据

### 2.1 Brand Overview 数据

| 指标 | 值 |
|------|-----|
| 样本品牌总数（sampleBrandCount） | 42 |
| 头部品牌销量集中度 CR10（topBrandSalesRate） | 79.11% |
| 头部品牌平均评分（topAvgRating） | 4.59 |
| 头部品牌平均价格（topAvgPrice） | $21.08 |

### 2.2 Brand Detail 汇总数据

- 样本 SKU 总数（sampleSkuCount）：100
- 样本月总销量（sampleTotalMonthlySales）：718,000
- 样本品牌总数（sampleBrandCount）：42

### 2.3 Top 40 品牌排名表

以下为 brand-detail 接口返回的 Top 40 品牌（按 sampleSalesRate 降序排列），共 42 个品牌全部列出：

| 排名 | 品牌名称 | SKU数 | 月销量 | 月收入($) | 销量份额 | 均价($) | 最低价($) | 最高价($) | 平均评分 | 平均评论数 |
|------|----------|-------|--------|-----------|----------|---------|-----------|-----------|----------|-----------|
| 1 | Philips Sonicare | 28 | 214,000 | 8,106,891 | 29.81% | 38.83 | 17.96 | 89.99 | 4.65 | 30,889 |
| 2 | Oral-B | 19 | 160,000 | 6,163,286 | 22.28% | 40.73 | 7.97 | 149.99 | 4.65 | 25,852 |
| 3 | Aquasonic | 2 | 44,000 | 1,699,677 | 6.13% | 39.95 | 39.95 | 39.95 | 4.50 | 83,769 |
| 4 | GENKENT | 2 | 37,000 | 389,130 | 5.15% | 11.99 | 9.99 | 13.99 | 4.60 | 23,442 |
| 5 | COSLUS | 3 | 37,000 | 395,034 | 5.15% | 13.32 | 9.99 | 16.99 | 4.53 | 2,329 |
| 6 | Steripod | 3 | 20,000 | 137,969 | 2.79% | 7.23 | 5.83 | 10.04 | 4.77 | 12,227 |
| 7 | 7MAGIC | 3 | 17,000 | 396,130 | 2.37% | 24.16 | 23.52 | 25.43 | 4.83 | 925 |
| 8 | Amazon Basics | 3 | 16,000 | 164,860 | 2.23% | 10.25 | 9.79 | 11.16 | 4.43 | 2,082 |
| 9 | GFWARE | 3 | 12,000 | 158,873 | 1.67% | 14.32 | 9.99 | 19.99 | 4.67 | 3,571 |
| 10 | kingheroes | 2 | 11,000 | 109,859 | 1.53% | 9.99 | 9.98 | 9.99 | 4.30 | 15,499 |
| 11 | SetSail | 1 | 10,000 | 59,900 | 1.39% | 5.99 | 5.99 | 5.99 | 4.50 | 5,836 |
| 12 | xiaohead | 1 | 9,000 | 85,410 | 1.25% | 9.49 | 9.49 | 9.49 | 4.40 | 1,800 |
| 13 | pisonicleara | 1 | 8,000 | 79,554 | 1.11% | 9.97 | 9.97 | 9.97 | 4.40 | 4,798 |
| 14 | Brushmo | 1 | 8,000 | 135,600 | 1.11% | 16.95 | 16.95 | 16.95 | 4.40 | 33,952 |
| 15 | Brightdeal | 1 | 7,000 | 95,988 | 0.97% | 13.49 | 13.49 | 13.49 | 4.40 | 4,877 |
| 16 | NEDIFON | 1 | 7,000 | 105,578 | 0.97% | 15.99 | 15.99 | 15.99 | 4.40 | 2,587 |
| 17 | Onlyone | 1 | 6,000 | 144,270 | 0.84% | 23.73 | 23.73 | 23.73 | 4.40 | 790 |
| 18 | Homtalker | 1 | 6,000 | 59,940 | 0.84% | 9.99 | 9.99 | 9.99 | 4.70 | 1,168 |
| 19 | Mspan | 1 | 5,000 | 34,950 | 0.70% | 6.99 | 6.99 | 6.99 | 4.70 | 22,658 |
| 20 | AJELU | 1 | 5,000 | 49,313 | 0.70% | 9.99 | 9.99 | 9.99 | 4.30 | 11,915 |
| 21 | POSWEENR | 1 | 5,000 | 49,814 | 0.70% | 9.96 | 9.96 | 9.96 | 4.30 | 1,256 |
| 22 | utimcare | 1 | 5,000 | 69,817 | 0.70% | 14.78 | 14.78 | 14.78 | 4.50 | 1,529 |
| 23 | Kuicur | 1 | 4,000 | 37,155 | 0.56% | 9.48 | 9.48 | 9.48 | 4.20 | 4,614 |
| 24 | DYCROL | 1 | 4,000 | 99,960 | 0.56% | 24.99 | 24.99 | 24.99 | 4.40 | 4,407 |
| 25 | GuruNanda | 1 | 4,000 | 22,817 | 0.56% | 9.99 | 9.99 | 9.99 | 4.60 | 2,834 |
| 26 | PDAPTMAG | 1 | 4,000 | 31,960 | 0.56% | 7.99 | 7.99 | 7.99 | 4.60 | 3,535 |
| 27 | Aoremon | 1 | 4,000 | 72,585 | 0.56% | 18.96 | 18.96 | 18.96 | 4.60 | 34,319 |
| 28 | WOJASAL | 1 | 4,000 | 39,920 | 0.56% | 9.98 | 9.98 | 9.98 | 4.50 | 664 |
| 29 | GottaShine | 1 | 4,000 | 60,337 | 0.56% | 14.94 | 14.94 | 14.94 | 4.50 | 1,000 |
| 30 | TINGOX | 1 | 4,000 | 55,960 | 0.56% | 13.99 | 13.99 | 13.99 | 4.30 | 18,781 |
| 31 | MOFELE | 1 | 4,000 | 39,960 | 0.56% | 9.99 | 9.99 | 9.99 | 4.40 | 751 |
| 32 | SEAGO | 1 | 3,000 | 50,970 | 0.42% | 16.99 | 16.99 | 16.99 | 4.60 | 3,808 |
| 33 | Brush Buddies | 1 | 3,000 | 14,029 | 0.42% | 4.78 | 4.78 | 4.78 | 4.50 | 286 |
| 34 | Zufudo | 1 | 3,000 | 56,295 | 0.42% | 18.69 | 18.69 | 18.69 | 4.30 | 898 |
| 35 | 7AM2M | 1 | 3,000 | 29,970 | 0.42% | 9.99 | 9.99 | 9.99 | 4.40 | 3,071 |
| 36 | Frekare | 1 | 3,000 | 20,966 | 0.42% | 6.99 | 6.99 | 6.99 | 4.60 | 258 |
| 37 | HEBEILF | 1 | 3,000 | 11,970 | 0.42% | 3.99 | 3.99 | 3.99 | 4.60 | 945 |
| 38 | HUACO CARE | 1 | 3,000 | 179,970 | 0.42% | 59.99 | 59.99 | 59.99 | 4.40 | 1,941 |
| 39 | Colgate | 1 | 3,000 | 29,880 | 0.42% | 9.96 | 9.96 | 9.96 | 4.60 | 17,543 |
| 40 | Voguish | 1 | 3,000 | 20,220 | 0.42% | 6.74 | 6.74 | 6.74 | 4.50 | 35,503 |
| 41 | HAPPYMOMO | 1 | 3,000 | 50,970 | 0.42% | 16.99 | 16.99 | 16.99 | 4.60 | 4,269 |
| 42 | keosaa | 1 | 3,000 | 23,070 | 0.42% | 7.69 | 7.69 | 7.69 | 4.50 | 2,219 |

### 2.4 份额分布描述

- **Top 2 品牌（Philips Sonicare + Oral-B）合计占 52.09% 的销量份额**，月销量分别为 214,000 和 160,000。
- **第 3 名 Aquasonic（6.13%）与第 2 名 Oral-B（22.28%）之间存在明显份额断层**，差距约 16 个百分点。
- 第 4-5 名 GENKENT 和 COSLUS 均为 5.15%，与第 3 名之间也存在约 1 个百分点的差距。
- 从第 6 名 Steripod（2.79%）开始，各品牌份额均低于 3%。
- **第 10 名之后的品牌份额均在 1.5% 以下**，第 20 名之后均在 0.7% 以下。
- **前 10 个品牌合计份额约 79.11%**（与 overview 返回的 topBrandSalesRate 一致）。

---

## 三、品类B：Resistance Bands 品牌数据

### 3.1 Brand Overview 数据

| 指标 | 值 |
|------|-----|
| 样本品牌总数（sampleBrandCount） | 57 |
| 头部品牌销量集中度 CR10（topBrandSalesRate） | 48.17% |
| 头部品牌平均评分（topAvgRating） | 4.50 |
| 头部品牌平均价格（topAvgPrice） | $27.37 |

### 3.2 Brand Detail 汇总数据

- 样本 SKU 总数（sampleSkuCount）：100
- 样本月总销量（sampleTotalMonthlySales）：382,000
- 样本品牌总数（sampleBrandCount）：57

### 3.3 Top 57 品牌排名表

以下为 brand-detail 接口返回的全部 57 个品牌（按 sampleSalesRate 降序排列）：

| 排名 | 品牌名称 | SKU数 | 月销量 | 月收入($) | 销量份额 | 均价($) | 最低价($) | 最高价($) | 平均评分 | 平均评论数 |
|------|----------|-------|--------|-----------|----------|---------|-----------|-----------|----------|-----------|
| 1 | Fit Simplify | 7 | 36,000 | 359,280 | 9.42% | 9.98 | 9.98 | 9.98 | 4.50 | 134,772 |
| 2 | Renoj | 7 | 36,000 | 393,272 | 9.42% | 11.35 | 8.49 | 15.99 | 4.56 | 25,142 |
| 3 | lianjindun | 1 | 20,000 | 239,800 | 5.24% | 11.99 | 11.99 | 11.99 | 4.60 | 6,373 |
| 4 | JAKKOFOXX | 3 | 17,000 | 127,250 | 4.45% | 7.42 | 7.16 | 7.95 | 4.40 | 7,826 |
| 5 | Spechance | 5 | 16,000 | 269,507 | 4.19% | 16.79 | 15.99 | 17.99 | 3.82 | 304 |
| 6 | Vergali | 3 | 14,000 | 296,703 | 3.66% | 20.52 | 19.79 | 21.99 | 4.80 | 21,211 |
| 7 | SoftGym | 4 | 13,000 | 1,036,315 | 3.40% | 79.99 | 79.99 | 79.99 | 4.50 | 3,959 |
| 8 | WIKDAY | 4 | 11,000 | 114,836 | 2.88% | 9.74 | 4.99 | 23.99 | 4.43 | 3,546 |
| 9 | Tribe Lifting | 2 | 11,000 | 219,670 | 2.88% | 19.97 | 19.97 | 19.97 | 4.65 | 3,836 |
| 10 | ROSAPOAR | 1 | 10,000 | 287,375 | 2.62% | 29.99 | 29.99 | 29.99 | 4.60 | 4,120 |
| 11 | A AZURELIFE | 1 | 10,000 | 90,071 | 2.62% | 9.99 | 9.99 | 9.99 | 4.50 | 15,140 |
| 12 | Jamestry | 1 | 10,000 | 199,900 | 2.62% | 19.99 | 19.99 | 19.99 | 4.50 | 362 |
| 13 | GLYLF | 1 | 10,000 | 859,800 | 2.62% | 85.98 | 85.98 | 85.98 | 4.70 | 515 |
| 14 | Kakuje | 1 | 10,000 | 69,900 | 2.62% | 6.99 | 6.99 | 6.99 | 4.40 | 3,145 |
| 15 | HPYGN | 2 | 10,000 | 239,860 | 2.62% | 29.98 | 19.99 | 39.97 | 4.50 | 6,475 |
| 16 | WHATAFIT | 2 | 9,000 | 238,244 | 2.36% | 27.97 | 27.97 | 27.97 | 4.60 | 35,458 |
| 17 | THERABAND | 2 | 9,000 | 116,480 | 2.36% | 12.94 | 12.92 | 12.96 | 4.55 | 10,803 |
| 18 | WSAKOUE | 2 | 9,000 | 223,910 | 2.36% | 18.49 | 6.99 | 29.99 | 4.60 | 4,257 |
| 19 | koulate | 1 | 8,000 | 70,766 | 2.09% | 8.99 | 8.99 | 8.99 | 4.60 | 385 |
| 20 | Ayombo | 3 | 7,000 | 161,982 | 1.83% | 22.64 | 13.97 | 26.97 | 4.57 | 1,246 |
| 21 | NANATI | 2 | 6,000 | 317,940 | 1.57% | 52.99 | 52.99 | 52.99 | 4.80 | 225 |
| 22 | WALITO | 2 | 5,000 | 73,367 | 1.31% | 17.49 | 12.99 | 21.98 | 4.75 | 12,872 |
| 23 | NZWNXDTQ | 1 | 5,000 | 64,117 | 1.31% | 12.99 | 12.99 | 12.99 | 4.40 | 686 |
| 24 | Sweetcrispy | 3 | 5,000 | 168,583 | 1.31% | 39.40 | 29.93 | 44.13 | 4.40 | 1,117 |
| 25 | VITEVER | 1 | 5,000 | 49,943 | 1.31% | 9.99 | 9.99 | 9.99 | 4.60 | 3,096 |
| 26 | Hshbxd | 1 | 5,000 | 58,236 | 1.31% | 11.99 | 11.99 | 11.99 | 4.60 | 3,262 |
| 27 | COFOF | 2 | 4,000 | 87,960 | 1.05% | 22.99 | 20.99 | 24.99 | 4.65 | 2,262 |
| 28 | HOXWC | 1 | 4,000 | 67,920 | 1.05% | 16.98 | 16.98 | 16.98 | 4.50 | 2,182 |
| 29 | Ogurey | 1 | 4,000 | 22,589 | 1.05% | 5.59 | 5.59 | 5.59 | 4.50 | 1,621 |
| 30 | TechStone | 1 | 4,000 | 33,183 | 1.05% | 8.99 | 8.99 | 8.99 | 4.50 | 17,851 |
| 31 | Niceday | 1 | 3,000 | 153,793 | 0.79% | 52.99 | 52.99 | 52.99 | 4.40 | 12,898 |
| 32 | RENRANRING | 1 | 3,000 | 32,541 | 0.79% | 11.99 | 11.99 | 11.99 | 4.30 | 1,463 |
| 33 | HAPBEAR | 1 | 3,000 | 77,970 | 0.79% | 25.99 | 25.99 | 25.99 | 4.40 | 537 |
| 34 | LEEKEY | 1 | 3,000 | 77,456 | 0.79% | 23.99 | 23.99 | 23.99 | 4.60 | 10,365 |
| 35 | IMENSEAS | 1 | 3,000 | 40,260 | 0.79% | 13.42 | 13.42 | 13.42 | 4.50 | 6,928 |
| 36 | Limm | 1 | 3,000 | 20,960 | 0.79% | 6.99 | 6.99 | 6.99 | 4.40 | 19,203 |
| 37 | MERACH | 2 | 3,000 | 334,256 | 0.79% | 114.99 | 89.99 | 139.99 | 4.45 | 45 |
| 38 | Sunny Health & Fitness | 1 | 3,000 | 158,970 | 0.79% | 52.99 | 52.99 | 52.99 | 4.40 | 34,863 |
| 39 | Hoedia | 2 | 3,000 | 68,970 | 0.79% | 22.99 | 22.99 | 22.99 | 4.35 | 86 |
| 40 | ODCPN | 1 | 3,000 | 83,441 | 0.79% | 27.99 | 27.99 | 27.99 | 4.60 | 654 |
| 41 | Hacole | 1 | 2,000 | 28,780 | 0.52% | 14.39 | 14.39 | 14.39 | 4.00 | 502 |
| 42 | KUZARO | 1 | 2,000 | 30,678 | 0.52% | 14.96 | 14.96 | 14.96 | 4.60 | 1,377 |
| 43 | VUSIGN | 1 | 2,000 | 94,190 | 0.52% | 46.95 | 46.95 | 46.95 | 4.60 | 468 |
| 44 | Muuruu | 2 | 2,000 | 119,980 | 0.52% | 59.99 | 59.99 | 59.99 | 4.60 | 117 |
| 45 | SEDOZIK | 1 | 2,000 | 169,980 | 0.52% | 84.99 | 84.99 | 84.99 | 4.60 | 798 |
| 46 | zhiamz | 1 | 2,000 | 19,980 | 0.52% | 9.99 | 9.99 | 9.99 | 4.50 | 1,434 |
| 47 | VEICK | 1 | 2,000 | 55,940 | 0.52% | 27.97 | 27.97 | 27.97 | 4.60 | 22,571 |
| 48 | SUNPOW | 1 | 2,000 | 59,980 | 0.52% | 29.99 | 29.99 | 29.99 | 4.60 | 8,185 |
| 49 | GHB | 2 | 2,000 | 86,170 | 0.52% | 52.99 | 52.99 | 52.99 | 4.60 | 1,026 |
| 50 | Kvittra | 1 | 2,000 | 19,980 | 0.52% | 9.99 | 9.99 | 9.99 | 4.40 | 1,043 |
| 51 | MQRW | 1 | 2,000 | 80,837 | 0.52% | 39.99 | 39.99 | 39.99 | 4.50 | 3,553 |
| 52 | VEVOR | 2 | 2,000 | 88,240 | 0.52% | 43.99 | 41.99 | 45.99 | 4.40 | 491 |
| 53 | GZJ | 1 | 1,000 | 61,657 | 0.26% | 59.99 | 59.99 | 59.99 | 4.10 | 150 |
| 54 | GIFTINBOX | 1 | 1,000 | 37,447 | 0.26% | 37.99 | 37.99 | 37.99 | 4.50 | 73 |
| 55 | Nuplot | 1 | 1,000 | 22,990 | 0.26% | 24.99 | 24.99 | 24.99 | 4.40 | 431 |
| 56 | ALSO GO | 1 | 1,000 | 65,290 | 0.26% | 65.29 | 65.29 | 65.29 | 4.40 | 629 |
| 57 | COOBONS FITNESS | 1 | 1,000 | 7,970 | 0.26% | 7.97 | 7.97 | 7.97 | 4.80 | 516 |

### 3.4 份额分布描述

- **Top 2 品牌（Fit Simplify + Renoj）合计占 18.84% 的销量份额**，月销量各为 36,000。两者份额相同，并列第一。
- **第 3 名 lianjindun（5.24%）与前两名（各9.42%）之间存在约 4 个百分点的差距**。
- 第 4-9 名的份额在 2.88%-4.45% 之间，各品牌之间差距较小。
- 第 10-15 名有 6 个品牌并列 2.62% 的份额（月销量各 10,000）。
- **前 10 个品牌合计份额约 48.17%**（与 overview 返回的 topBrandSalesRate 一致）。
- 第 20 名之后的品牌份额均在 2% 以下。

---

## 四、两品类客观对比

### 4.1 核心指标对比

| 对比维度 | Electric Toothbrush | Resistance Bands |
|----------|---------------------|------------------|
| 样本品牌总数 | 42 | 57 |
| 样本 SKU 总数 | 100 | 100 |
| 样本月总销量 | 718,000 | 382,000 |
| CR10（前10品牌销量占比） | 79.11% | 48.17% |
| 头部品牌平均评分 | 4.59 | 4.50 |
| 头部品牌平均价格 | $21.08 | $27.37 |

### 4.2 头部品牌集中度对比

- Electric Toothbrush 的 CR10 为 79.11%，Resistance Bands 的 CR10 为 48.17%，两者相差约 31 个百分点。
- Electric Toothbrush 中前 2 个品牌（Philips Sonicare + Oral-B）即占 52.09%，超过 Resistance Bands 整个 CR10。
- Resistance Bands 中第 1 名 Fit Simplify 的份额为 9.42%，远低于 Electric Toothbrush 第 1 名 Philips Sonicare 的 29.81%。

### 4.3 品牌数量与份额分布对比

- Resistance Bands 有 57 个品牌分享 100 个样本 SKU，Electric Toothbrush 有 42 个品牌分享 100 个样本 SKU。
- Electric Toothbrush 的 Top 2 品牌合计拥有 47 个 SKU（28+19），占样本 SKU 的 47%；Resistance Bands 的 Top 2 品牌合计拥有 14 个 SKU（7+7），占样本 SKU 的 14%。
- Electric Toothbrush 中排名第 10 之后的品牌均只有 1 个 SKU；Resistance Bands 中排名第 10 之后仍有部分品牌拥有 2-3 个 SKU。

### 4.4 价格区间对比

- Electric Toothbrush 价格范围：$3.99（HEBEILF）至 $149.99（Oral-B），头部品牌均价 $21.08。
- Resistance Bands 价格范围：$4.99（WIKDAY 最低价）至 $139.99（MERACH），头部品牌均价 $27.37。
- Electric Toothbrush 中均价最高的 Top 10 品牌是 Oral-B（$40.73），Resistance Bands 中均价最高的 Top 10 品牌是 SoftGym（$79.99）。

### 4.5 评分对比

- Electric Toothbrush 中评分最高的品牌是 7MAGIC（4.83 分），评分最低的是 Kuicur（4.20 分）。
- Resistance Bands 中评分最高的品牌有 Vergali、NANATI 和 COOBONS FITNESS（均为 4.80 分），评分最低的是 Spechance（3.82 分）。
- 两个品类整体评分区间相近，大部分品牌评分在 4.3-4.7 之间。

### 4.6 品牌份额断层对比

- **Electric Toothbrush 存在明显的"双寡头"格局**：前 2 名合计 52.09%，第 3 名仅 6.13%，份额骤降约 16 个百分点。
- **Resistance Bands 无明显寡头**：前 2 名各 9.42%，第 3 名 5.24%，下降相对平缓，各品牌间差距较小。

---

## 五、接口能力评估

### 5.1 brand-overview 返回字段

| 字段名 | 说明 | 数据可用性 |
|--------|------|-----------|
| sampleBrandCount | 样本品牌总数 | 有值 |
| topBrandSalesRate | 头部品牌（Top 10）销量集中度 | 有值 |
| topAvgRating | 头部品牌平均评分 | 有值 |
| topAvgPrice | 头部品牌平均价格 | 有值 |

**总计 4 个字段**，全部有数据返回。

### 5.2 brand-detail 返回字段

**顶层汇总字段：**

| 字段名 | 说明 | 数据可用性 |
|--------|------|-----------|
| sampleSkuCount | 样本 SKU 总数 | 有值 |
| sampleTotalMonthlySales | 样本月总销量 | 有值 |
| sampleBrandCount | 样本品牌总数 | 有值 |

**每个品牌级别字段（brands 数组）：**

| 字段名 | 说明 | 数据可用性 |
|--------|------|-----------|
| brandName | 品牌名称 | 有值 |
| sampleSkuCount | 该品牌 SKU 数量 | 有值 |
| sampleGroupMonthlySales | 该品牌月销量 | 有值 |
| sampleGroupMonthlyRevenue | 该品牌月收入 | 有值 |
| sampleSalesRate | 该品牌销量份额 | 有值 |
| sampleAvgPrice | 该品牌平均价格 | 有值 |
| sampleMinPrice | 该品牌最低价 | 有值 |
| sampleMaxPrice | 该品牌最高价 | 有值 |
| sampleAvgRating | 该品牌平均评分 | 有值 |
| sampleAvgRatingCount | 该品牌平均评论数 | 有值 |
| sampleProducts | 该品牌代表商品列表（含完整产品信息） | 有值 |

**sampleProducts 中每个产品的字段（与 products/search 返回一致）：**

完整字段列表包括：asin, parentAsin, title, imageUrl, brandName, price, listingDate, fulfillment, keywords, categoryPath, categoryId, bsrRank, bsrCategory, bsrGrowth, bsrGrowthRate, subBsrRank, subBsrCategory, subBsrGrowth, subBsrGrowthRate, atLeastMonthlySales, atLeastMonthlyRevenue, salesGrowthRate, atLeastParentMonthlySales, atLeastParentMonthlyRevenue, parentSalesGrowthRate, rating, ratingCount, ratingMonthlyNew, ratingConversionRate, isBestSeller, isAmazonChoice, isNewRelease, hasAPlus, hasVideo, fbaFee, profitMargin, sellerCount, buyboxSeller, sellerLocation, soldBySellerName, soldBySellerCountryCode, weight, size, packageWeight, packageSize, variantCount, lqs, qaCount

其中以下字段在所有抽样数据中均为 `null`：weight, size, packageSize, sellerLocation, lqs, qaCount。profitMargin 也均为 null。fbaFee 部分产品有值。

### 5.3 接口缺少的数据维度

以下是品牌分析中常见但 API 未提供的数据维度：

1. **品牌历史趋势数据** -- 无法获取品牌份额随时间的变化（月度/季度/年度对比）
2. **品牌级别的广告数据** -- 无广告花费、ACoS、广告份额等信息
3. **品牌旗舰店数据** -- 无品牌旗舰店流量、转化率等
4. **品牌注册状态** -- 无法判断品牌是否进行了亚马逊品牌注册（Brand Registry）
5. **品牌所属公司/母品牌关系** -- 如 Oral-B 属于 P&G，API 未返回此层级信息
6. **新品牌 vs 老品牌区分** -- 无品牌入驻时间字段（仅有单 SKU 的 listingDate）
7. **品牌级别的退货率/投诉率**

---

## 六、数据局限性

1. **样本局限性：** brand-detail 基于 100 个样本 SKU 进行品牌聚合。Electric Toothbrush 搜索结果有 10,588 条（来自 search 接口 meta.total），但 brand-detail 仅基于前 100 个 SKU 的数据。这意味着长尾品牌可能未被收录。

2. **关键词污染（Electric Toothbrush）：** 如数据质量验证中所述，"electric toothbrush" 的搜索结果混入了替换刷头（Replacement Heads）品类。因此，Philips Sonicare 的 28 个 SKU 和 Oral-B 的 19 个 SKU 中可能包含刷头配件，而非全部为电动牙刷主机。这会影响品牌均价、SKU 数量等指标的准确性。

3. **销量数据为估算值：** API 返回的字段名为 "atLeastMonthlySales"，表明这是最低估计值而非精确值。品牌级别的 sampleGroupMonthlySales 基于这些估计值汇总。

4. **CR10 定义不明确：** brand-overview 中的 topBrandSalesRate 为 79.11%（Electric Toothbrush），但 API 未明确说明"top"是指前多少个品牌。通过验算 brand-detail 前 10 个品牌的份额之和可以确认，这个数值与前 10 品牌合计份额基本吻合。

5. **时间窗口未知：** API 未明确返回数据所对应的时间窗口（是最近 30 天、最近一个自然月、还是其他时段）。

6. **部分字段缺失：** weight, size, packageSize, sellerLocation, lqs, qaCount, profitMargin 在所有产品中均返回 null，无法用于分析。

---

## 七、结论（仅基于数据事实）

1. **品牌数量：** Electric Toothbrush 有 42 个品牌（100 个样本 SKU），Resistance Bands 有 57 个品牌（100 个样本 SKU）。在相同样本 SKU 数量下，Resistance Bands 的品牌数量多出 35.7%。

2. **销量集中度差异显著：** Electric Toothbrush 的 CR10 为 79.11%，Resistance Bands 的 CR10 为 48.17%。Electric Toothbrush 的头部品牌集中度比 Resistance Bands 高出约 31 个百分点。

3. **Electric Toothbrush 前 2 品牌占据过半份额：** Philips Sonicare（29.81%）和 Oral-B（22.28%）合计占 52.09%。第 3 名 Aquasonic 仅 6.13%，与前两名之间存在约 16 百分点的明显断层。

4. **Resistance Bands 品牌份额分布相对均匀：** 第 1 名 Fit Simplify 和第 2 名 Renoj 均为 9.42%。从第 1 名到第 10 名，份额从 9.42% 逐步下降到 2.62%，未出现类似 Electric Toothbrush 的陡降。

5. **样本月总销量：** Electric Toothbrush 为 718,000 件，Resistance Bands 为 382,000 件，前者约为后者的 1.88 倍。

6. **价格差异：** Electric Toothbrush 头部品牌均价 $21.08，Resistance Bands 头部品牌均价 $27.37。但需注意 Electric Toothbrush 数据混入了低价刷头配件，可能拉低了均价。

7. **数据质量注意事项：** Electric Toothbrush 的分析结果因关键词污染（混入刷头配件）而存在偏差。Resistance Bands 的数据质量经验证较为可靠。
