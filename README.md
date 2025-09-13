
# Data Cleaning & Reporting

## Overview
This project demonstrates how to clean raw sales data and generate a professional one-page report with visual insights.

## Dataset
- `raw_sales_data.csv`: Messy dataset with missing values, inconsistent formats, and duplicates.
- `clean_sales_data.csv`: Cleaned and normalized dataset.

## Process (in `clean_and_report.py`)
- Standardized date formats
- Fixed inconsistent region names
- Converted sales to numeric
- Removed missing/invalid values
- Saved cleaned dataset for analysis

## Reporting
The script generates:
- `sales_by_region.png`: Total sales by region
- `sales_by_product.png`: Total sales by product
- `sales_report.pdf`: One-page PDF report with charts and summary table

## Skills Demonstrated
- Data cleaning with Pandas
- Visualization with Matplotlib
- Automated reporting with ReportLab
- Communicating insights for stakeholders

## How to Run
1. Clone this repository
2. Install dependencies:
   ```bash
   pip install pandas matplotlib reportlab
   ```
3. Run script:
   ```bash
   python scripts/clean_and_report.py
   ```
4. Outputs:
   - Clean dataset → `data/clean_sales_data.csv`
   - Charts → `reports/`
   - PDF report → `reports/sales_report.pdf`
