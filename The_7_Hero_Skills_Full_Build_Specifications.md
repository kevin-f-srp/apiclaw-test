# The 7 Hero Skills — Full Build Specifications

## Skill 1: Market Entry Analyzer

**Target user**: New sellers or brands evaluating whether to enter a product category on Amazon.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-market-entry-analyzer` |
| **API Endpoints** | `/openapi/v2/markets/search`, `/openapi/v2/products/price-band-overview`, `/openapi/v2/products/brand-overview` |
| **What It Does** | Takes a category path (e.g. Electronics > Headphones). Calls markets/search to get monthly demand, avg price, gross margin %, and competition level. Then calls price-band-overview to find the hottest price band and best opportunity band. Then calls brand-overview to get brand concentration (CR10) and whether the market is dominated by a few brands or fragmented. Returns a structured market entry report with a recommendation score. |
| **Agent Benefit** | One API call sequence gives the full category landscape. An agent can evaluate 50-100 markets per session and automatically surface the best ones to enter — work that would take a human analyst days. |

## Skill 2: Blue Ocean Product Finder

**Target user**: Amazon sellers looking for untapped product opportunities with high demand and low competition.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-blue-ocean-finder` |
| **API Endpoints** | `/openapi/v2/products/search` (modes: high-demand-low-barrier, emerging, underserved) |
| **What It Does** | Uses the 14 built-in product selection presets to scan a category. Filters for products with: monthly_revenue_min=10000, review_count_max=100, rating_min=4.0. Returns a ranked list of opportunities with estimated monthly revenue, entry difficulty score, and BSR trend. Uses the 'emerging' and 'underserved' modes to surface niches before they become competitive. |
| **Agent Benefit** | An agent running this skill can scan 10,000+ products and return only the blue ocean opportunities — results that would take a human researcher weeks to find manually. Human limit: 100 products/day. Agent limit: 10,000+/day. |

## Skill 3: Competitor Intelligence Monitor

**Target user**: Existing Amazon sellers who want to track what competitors are doing in real time.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-competitor-monitor` |
| **API Endpoints** | `/openapi/v2/products/competitor-lookup`, `/openapi/v2/realtime/product` |
| **What It Does** | Input a keyword, brand name, or ASIN. Calls competitor-lookup to get full competitor landscape: pricing, BSR ranks, review counts, monthly sales estimates, fulfillment type (FBA/FBM), badge status. Then sets up a monitoring loop using realtime/product — checks live price and BSR for each competitor ASIN. If price_changed() or BSR drops detected, triggers alert_agent() with structured notification. Runs on a configurable schedule. |
| **Agent Benefit** | 24/7 continuous monitoring with second-level price change detection. Multi-dimensional lookup — find competitors by keyword OR brand name OR ASIN. Replaces manual checking and expensive repricing SaaS tools. |

## Skill 4: Review Intelligence Extractor

**Target user**: Product developers, brands, and sellers who want to understand what customers actually want and what is wrong with competing products.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-review-intelligence` |
| **API Endpoints** | `/openapi/v2/reviews/analyze` |
| **What It Does** | Input one or more ASINs. Calls reviews/analyze with analysis_types=['sentiment', 'keywords', 'pain_points', 'feature_requests']. The API pre-processes 1B+ reviews and returns: overall sentiment score, top_complaints list, top_praise list, feature_gaps list, and feature_requests list. Output is already structured — no NLP processing required by the agent. Millions of reviews condensed into 10 actionable insights. |
| **Agent Benefit** | Token cost reduced by 95% compared to feeding raw reviews to an LLM. Agent gets immediately actionable structured output. Ideal input for product improvement decisions, listing copy, and ad creative strategy. |

## Skill 5: Dynamic Pricing Intelligence Agent

**Target user**: Amazon sellers who need to adjust prices dynamically based on what the market is doing right now.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-pricing-intelligence` |
| **API Endpoints** | `/openapi/v2/realtime/product`, `/openapi/v2/products/price-band-overview`, `/openapi/v2/products/price-band-detail` |
| **What It Does** | Accepts a list of seller ASINs. For each ASIN: calls realtime/product to get current live price and competitor prices. Calls price-band-overview to identify the hottest price band (highest sales share) and best opportunity band (highest opportunity index). Calls price-band-detail to get per-band SKU count, CR3 concentration, and avg rating. Returns: market_price, competitor_prices, recommended_price_band, and margin_signal for each ASIN. Agent then makes the pricing decision using this data. |
| **Agent Benefit** | This is the data layer for a pricing agent — not a pricing SaaS tool. The agent makes the final decision. APIClaw supplies real-time signals. Replacing traditional repricing tools that cost $1,000+/month for 10 seats. |

## Skill 6: Market Radar — Daily Trend Scanner

**Target user**: Sellers, investors, and aggregators who want to catch category trends as they emerge — before competitors notice.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-market-radar` |
| **API Endpoints** | `/openapi/v2/markets/search` (sample_type: by_sale_100), `/openapi/v2/products/search` (modes: emerging, new-release) |
| **What It Does** | Accepts a watchlist of category paths. Runs a configurable daily scan using schedule.every(15).minutes.do(daily_scan). For each category: calls markets/search with sample_type='by_sale_100' to get BSR movement data. Extracts signals using extract_signals(market). If signals['trending_up'] is detected, calls notify_agent() with category name, demand change %, BSR velocity, and new entrant count. Also scans for new product launches in top-100 positions using products/search with mode='new-release'. |
| **Agent Benefit** | Flowing real-time signals — not static weekly reports. BSR updated every 15 minutes. Agent runs autonomously and catches emerging trends 2-4 weeks before they become obvious, giving sellers first-mover advantage. |

## Skill 7: Cross-Border Seller Competitive Analysis

**Target user**: Chinese cross-border sellers on Amazon US who want to understand their competitive position and find the right categories to enter.

| Field | Description |
|-------|-------------|
| **Install Command** | `$ npx skills add SerendipityOneInc/apiclaw-crossborder-seller-intel` |
| **API Endpoints** | `/openapi/v2/products/competitor-lookup`, `/openapi/v2/products/brand-detail`, `/openapi/v2/products/price-band-detail` |
| **What It Does** | This skill specifically targets the cross-border seller use case. Calls competitor-lookup and brand-detail to identify Chinese seller concentration in a category — maps the brand-seller landscape including Chinese seller cases. Identifies FBM-friendly opportunities for sellers who prefer merchant-fulfilled logistics. Uses price-band-detail to find price bands where Chinese sellers are under-represented (opportunity) vs dominant (avoid). Returns a structured entry recommendation with risk score. |
| **Agent Benefit** | Purpose-built for cross-border sellers. Surfaces categories where Chinese sellers can win vs where the market is already saturated by Chinese competition. The only skill that specifically addresses the cross-border Amazon seller use case. |
