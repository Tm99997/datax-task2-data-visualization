# Task 2 — Data Visualization and Storytelling
**DataX Labs Data Analyst Internship**

## Overview
This repository contains all deliverables for Task 2: building visualizations that convey a compelling business story from sales data.

**Dataset:** Superstore Sales (2022–2024) — modelled on the classic Kaggle "Superstore" dataset (Sales, Profit, Discount, Region, Category, Sub-Category, Segment)

**Tool used:** Python (Matplotlib + Seaborn) instead of Tableau/Power BI — chosen as a free, code-based alternative that produces the same chart types and storytelling structure.

---

## Files
| File | Description |
|------|-------------|
| `superstore_sales.csv` | Sales dataset used for analysis (2,000 orders) |
| `make_charts.py` | Script that generates all 6 charts |
| `build_report.py` | Script that assembles the charts into a PDF storyboard |
| `Task2_Visual_Storytelling_Report.pdf` | **Main deliverable** — full visual report with insights |
| `charts/` | Individual PNG chart exports |
| `README.md` | This file |

---

## The Story — 6 Charts, 6 Insights

| # | Chart | Type | Key Insight |
|---|-------|------|-------------|
| 1 | Monthly Sales Trend | Line + area | Sales swing between $29K–$78K monthly — seasonal, not linear growth |
| 2 | Profit by Category | Horizontal bar | Furniture is the only category losing money (-$44K) |
| 3 | Discount vs Profit | Scatter | Discounts above 20% consistently erase profit |
| 4 | Sales by Region | Bar | East region leads in total sales ($593K) |
| 5 | Sub-Category × Region | Heatmap | Tables and Bookcases lose money in every region |
| 6 | Segment Share | Donut | Consumer segment drives 50% of all sales |

---

## Design Principles Followed
- **Right chart for the data** — line for trends, bar for comparisons, scatter for relationships, heatmap for two-dimensional patterns, one donut chart only (avoided pie overuse)
- **Minimal color use** — a consistent navy/blue palette, with red reserved only to flag losses/risk
- **One insight per chart** — every chart title states the takeaway, not just the metric
- **Context added** — each chart includes a written "Insight" callout explaining the business implication
- **Business-focused, not just visual** — the report ends with concrete recommendations tied to the data

---

## Business Recommendations
1. Cap discounts at 15–20% to protect margins
2. Re-price or discontinue the Tables sub-category
3. Expand investment in Technology (highest margin category)
4. Plan inventory/staffing around seasonal demand swings
5. Investigate why Home Office segment lags Consumer and Corporate

---

## How to Reproduce
```bash
pip install pandas numpy matplotlib seaborn reportlab

python generate_data.py     # creates superstore_sales.csv
python make_charts.py       # creates charts/ folder with 6 PNGs
python build_report.py      # assembles Task2_Visual_Storytelling_Report.pdf
```
