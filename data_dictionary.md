# Data Dictionary: `superstore_india_clean.csv`

| Column | Type | Description |
|---|---|---|
| Order ID | Text | Unique order identifier (one product line per order) |
| Order Date | Date | Date the order was placed (YYYY-MM-DD) |
| Ship Date | Date | Date the order shipped |
| Ship Mode | Text | Standard, Express or Same Day |
| Customer ID | Text | Unique customer code (200 customers) |
| Customer Name | Text | Customer full name, title-cased |
| Segment | Text | Consumer, Corporate or Home Office |
| Region | Text | North, South, East or West |
| City | Text | City of delivery; `Unknown` where the source was blank |
| Category | Text | Technology, Furniture or Office Supplies |
| Product | Text | Product name (12 products) |
| Unit Price | Number | List price per unit in INR |
| Quantity | Integer | Units ordered |
| Discount | Decimal | Discount rate, 0 to 0.30 |
| Sales | Number | Revenue after discount in INR |
| Profit | Number | Profit in INR (can be negative) |
| Year | Integer | Derived from Order Date |
| Quarter | Text | Q1 to Q4 |
| Month | Integer | 1 to 12 |
| Month Name | Text | Jan to Dec |
| Profit Margin | Decimal | Profit / Sales |
| Shipping Days | Integer | Ship Date minus Order Date |

## Tableau calculated fields to create
```
Profit Ratio      = SUM([Profit]) / SUM([Sales])
Discount Band     = IF [Discount] = 0 THEN "0%"
                    ELSEIF [Discount] <= 0.10 THEN "1-10%"
                    ELSEIF [Discount] <= 0.20 THEN "11-20%"
                    ELSE "21-30%" END
Profit Flag       = IF SUM([Profit]) < 0 THEN "Loss" ELSE "Profit" END
Selected Metric   = CASE [Metric Parameter]
                    WHEN "Sales" THEN SUM([Sales])
                    WHEN "Profit" THEN SUM([Profit])
                    WHEN "Quantity" THEN SUM([Quantity]) END
YoY Sales Growth  = (SUM([Sales]) - LOOKUP(SUM([Sales]), -1)) / ABS(LOOKUP(SUM([Sales]), -1))
```
