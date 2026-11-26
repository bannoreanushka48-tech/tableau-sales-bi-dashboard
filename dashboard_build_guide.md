# Dashboard Build Guide (Tableau Public)

Estimated time: 2 to 3 hours. Tableau Public must be installed (free) from public.tableau.com.

## 1. Connect the data
1. Open Tableau Public, then **Connect > Text file**, choose `data/cleaned/superstore_india_clean.csv`.
2. On the Data Source tab check types: Order Date and Ship Date = Date; Discount, Profit Margin = Number (decimal); Year, Month, Quantity = Number (whole).
3. Right-click **City** > Geographic Role > City. Tableau will plot Indian cities. Rows with City = `Unknown` will show as unrecognised; that is expected, so exclude them from the map only.
4. Create the calculated fields listed in `data_dictionary.md`.
5. Create a parameter **Metric Parameter** (String list: Sales, Profit, Quantity), then show it (right-click > Show Parameter).

## 2. Build the worksheets
Name each sheet exactly as shown so the dashboard is easy to assemble.

| # | Sheet name | Build |
|---|---|---|
| 1 | KPI Sales | Text mark, `SUM(Sales)`, format as `₹#,##0.0,,"M"` |
| 2 | KPI Profit | Same with `SUM(Profit)` |
| 3 | KPI Margin | `Profit Ratio`, format as percentage |
| 4 | KPI Orders | `COUNTD(Order ID)` |
| 5 | KPI Customers | `COUNTD(Customer ID)` |
| 6 | Sales Trend | Columns: Order Date (Month, continuous). Rows: `Selected Metric`. Colour by Year. Add trend line. |
| 7 | Regional Map | Columns: Longitude, Rows: Latitude (from City). Size = Sales, colour = Profit Ratio (diverging red/green, centre 0). |
| 8 | Region Bar | Rows: Region, Columns: Sales and Profit side by side. Sort descending. |
| 9 | Category Profit | Rows: Category, Columns: Sales; colour by `Profit Ratio`. Add Sub-category via Product as a drill hierarchy (Category > Product). |
| 10 | Top Products | Rows: Product, Columns: Sales. Filter Top 10 by Sales. Colour by Profit Flag. |
| 11 | Segment Split | Pie or bar: Segment by Sales, labels show % of total. |
| 12 | Top Customers | Rows: Customer Name, Columns: Sales. Filter Top 10. |
| 13 | Discount Impact | Columns: Discount Band, Rows: `Profit Ratio`. Bar chart, colour by Profit Flag. This is the key insight chart. |
| 14 | Shipping | Columns: Ship Mode, Rows: AVG(Shipping Days). Optional. |

## 3. Add filters
On sheets 6 to 13, drag these to Filters, then **Apply to Worksheets > Selected Worksheets** and select all dashboard sheets:
- Year (multi-select dropdown)
- Region (multi-select dropdown)
- Category (single-value list)
- Segment (multi-select)
- Order Date (range slider)

## 4. Assemble the dashboard
1. **New Dashboard**, set size to Automatic or Range (min 1000 x 700) so it adapts.
2. Layout (Tiled, using horizontal and vertical containers):
   - Top row: title and five KPI tiles
   - Second row: Sales Trend (wide) and Metric Parameter and filters panel on the right
   - Third row: Regional Map, Region Bar, Category Profit
   - Bottom row: Top Products, Top Customers, Segment Split, Discount Impact
3. Show the filter controls from one sheet and make them floating or placed in the right panel, using the "Apply to worksheets" setting from step 3.

## 5. Interactivity
- **Filter actions:** Dashboard > Actions > Add Action > Filter. Source: Regional Map and Region Bar. Target: all other sheets. Run on **Select**. This lets viewers click a region to filter everything.
- **Highlight action:** Source: Category Profit, run on Hover.
- **Tooltips:** edit each tooltip to show Sales, Profit, Profit Ratio and Orders in plain language.
- **Navigation/Reset button:** insert a Navigation object or use the "Show All" filter reset.
- **Titles and captions:** add a one-line takeaway under key charts (see `insights.md`).

## 6. Highlight key insights
Add a text box "Key Insights" to the dashboard with 3 to 4 bullet points taken from `insights.md`. Use red for loss-making items and green for strong performers consistently.

## 7. Publish
1. File > Save to Tableau Public As..., sign in, name it **Superstore India Sales Dashboard**.
2. Copy the public URL into the README.
3. Download the workbook (`.twbx`) from your Tableau Public profile and save it in `tableau/`.
4. Take screenshots of the dashboard and store them in `screenshots/`.

## 8. Push to GitHub
```bash
git init
git add .
git commit -m "Tableau BI dashboard: data, cleaning script, docs"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

## Submission checklist
- [ ] Tableau Public link works in a private browser window
- [ ] `.twbx`, raw and cleaned CSV, docs and screenshots are in the repo
- [ ] README has your name, dashboard link and LinkedIn link filled in
- [ ] LinkedIn post published with dashboard screenshot and GitHub link
- [ ] All four weekly projects submitted
