# Key Business Insights

Figures are computed from `data/cleaned/superstore_india_clean.csv` (2,355 orders, 200 customers). 2026 covers January to 26 November only.

## Headline numbers
- Total sales: about ₹4.33 crore (₹43.3M)
- Total profit: about ₹34.7 lakh (₹3.47M), an overall margin of 8.0%

## 1. Discounts above 20% destroy profit
| Discount band | Profit margin |
|---|---|
| 0% | 16.4% |
| Up to 10% | 9.6% |
| 11 to 20% | 0.8% |
| 21 to 30% | -10.8% |

Orders discounted 21 to 30% (about ₹5.1M of sales) lose money overall. **Recommendation:** cap discounts at 10 to 15% and require approval above that.

## 2. Technology sells the most but earns the least
Technology brings in 54% of sales but only a 5.6% margin. Office Supplies is just 2% of sales yet has a 24.8% margin. Furniture sits in between at 10.2%. Laptops alone are 30% of total revenue at a thin margin. **Recommendation:** bundle high-margin Office Supplies and accessories (headphones, 28% margin by design) with Technology orders.

## 3. Standing Desk is the profit leader
Standing Desk earns the highest profit of any product (about ₹8.1L) from only ₹5.6M of sales, ahead of Laptop, which sells 2.3x as much but earns less profit.

## 4. Regional picture
South (₹13.2M) and West (₹12.4M) lead on revenue; East is the smallest region (₹7.0M) and has the lowest-selling cities, such as Kolkata and Guwahati. Margins are almost identical across regions (7.9% to 8.3%), so the gap is volume, not pricing. **Recommendation:** focus growth marketing on East.

## 5. Seasonality
October is the peak month (₹5.2M), about 45% above the monthly average, followed by November (₹4.4M), consistent with the festive season. February is the weakest month. **Recommendation:** build inventory and campaigns ahead of September.

## 6. Customers
Home Office is the largest segment by sales (₹17.1M) but has the lowest margin (7.6%). Corporate is the smallest but most profitable (8.7%). **Recommendation:** grow Corporate accounts.

## Data quality note
56 orders have no City and were labelled `Unknown`; they are excluded from the map but included in all totals.
