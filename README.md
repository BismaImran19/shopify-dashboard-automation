# Shopify Sales Dashboard Automation

An ETL pipeline that extracts e-commerce order data, transforms it into business-ready metrics using Pandas, and prepares it for automated reporting.

## Current status
- ✅ Data extraction (currently using a mock data generator matching Shopify's API schema — see note below)
- ✅ Transformation layer: flattens nested order data and calculates 6 business metrics
- ✅ Output to Excel (multi-tab workbook)
- 🔜 Google Sheets API integration
- 🔜 Looker Studio live dashboard
- 🔜 GitHub Actions daily scheduling + email alerts

## Why mock data?
Real Shopify API access requires merchant approval on Partners-created development stores, which is currently pending. The extraction layer was built to exactly mirror Shopify's real API response schema (`orders`, `line_items`, `shipping_address`, etc.), so swapping in the live API later requires no changes to the transformation or loading logic — only the extraction source.

## Metrics calculated
- Revenue by day
- Top products by revenue
- Revenue by region
- Top 10 customers by spend
- Refund rate
- Summary KPIs (total revenue, total orders, average order value)

## Tech stack
Python · Pandas · openpyxl · (Google Sheets API, Looker Studio — in progress)

## Project structure
```
shopify-dashboard/
├── fake_data.py          # mock data generator matching Shopify API schema
├── transform.py          # extraction, flattening, and metric calculations
├── dashboard_output.xlsx # generated output (not tracked in git)
└── README.md
```