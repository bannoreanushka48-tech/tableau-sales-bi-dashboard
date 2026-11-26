# Superstore India: Interactive Sales BI Dashboard (Tableau Public)

An interactive business intelligence dashboard analysing three years of retail sales (2024 to Nov 2026) across four Indian regions, three product categories and three customer segments.

**Live dashboard:** `<paste your Tableau Public link here>`
**Author:** `<your name>` | **LinkedIn:** `<your LinkedIn post link>`

## Business questions answered
1. How are sales and profit trending over time, and when is the peak season?
2. Which regions, cities and categories drive revenue, and which drive profit?
3. Who are the most valuable customers and segments?
4. Is discounting helping or hurting profitability?

## Repository structure
```
tableau-bi-dashboard/
├── data/
│   ├── raw/superstore_india_raw.csv        # messy source extract (2,480 rows)
│   └── cleaned/
│       ├── superstore_india_clean.csv      # Tableau-ready data (2,355 rows)
│       └── cleaning_log.txt                # what the cleaning step changed
├── scripts/clean_data.py                   # reproducible cleaning pipeline
├── docs/
│   ├── data_dictionary.md                  # every column explained
│   ├── dashboard_build_guide.md            # step-by-step Tableau build
│   └── insights.md                         # key findings and recommendations
├── tableau/                                # put your .twbx workbook here
└── screenshots/                            # put dashboard screenshots here
```

## Data cleaning summary
Run `python scripts/clean_data.py` to reproduce. Steps: trimmed whitespace, removed 35 duplicates, standardised three mixed date formats, fixed region/name casing, stripped currency symbols from Sales, rescaled discounts entered as whole percentages, filled missing segments from customer history, recovered missing quantities from Sales / Price, and dropped invalid or future-dated rows. Added Year, Quarter, Month, Profit Margin and Shipping Days fields. Full counts are in `data/cleaned/cleaning_log.txt`.

## Dashboard features
- **KPI tiles:** total sales, profit, profit margin, orders, customers
- **Sales trend:** monthly line chart with year comparison
- **Regional view:** city map (sized by sales, coloured by profit ratio) plus region bar chart
- **Category and product:** sales vs profit by category, top products
- **Customer view:** segment split and top 10 customers
- **Discount analysis:** profit margin by discount band
- **Interactivity:** Year, Region, Category and Segment filters, dashboard actions (click a region to filter all charts), tooltips and a parameter-driven metric switch

## Tools
Tableau Public, Excel/CSV, Python (pandas) for cleaning.

## How to reproduce
1. Clone this repo and run `python scripts/clean_data.py` (or use the cleaned CSV directly).
2. Open Tableau Public, connect to `data/cleaned/superstore_india_clean.csv`.
3. Follow `docs/dashboard_build_guide.md`.
4. Save the workbook to Tableau Public, then export a `.twbx` copy into `tableau/`.

## Note on data
The dataset is synthetic, generated for this learning project to mimic a retail sales extract with realistic data quality problems. It does not represent a real company.
