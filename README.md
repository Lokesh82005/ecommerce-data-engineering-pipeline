# End-to-End E-commerce Data Engineering Pipeline

## Project Overview

This project demonstrates an end-to-end data engineering pipeline using Python, PySpark, and Databricks.

Data is extracted from DummyJSON REST APIs, stored as raw JSON files, processed through Bronze, Silver, and Gold layers, and analyzed using Databricks SQL.

## Technologies Used

- Python
- REST API
- Databricks
- PySpark
- Delta Lake
- Unity Catalog Volumes
- Databricks SQL
- Git and GitHub

## Architecture

DummyJSON API → Python Requests → Bronze Layer → Silver Layer → Gold Layer → SQL Analytics

## Data Sources

- Products API
- Users API
- Carts API

## Medallion Architecture

### Bronze Layer
- Extracted raw JSON data.
- Stored products, users, and carts data.
- Created Bronze Delta tables.

### Silver Layer
- Checked missing values.
- Removed duplicate records.
- Handled missing brand values.
- Renamed columns and created clean Delta tables.

### Gold Layer
- Flattened nested cart product arrays using explode.
- Joined products, users, and carts data.
- Created a business-ready Gold table.

### SQL Analytics
- Analyzed product quantities.
- Calculated cart values by country and city.
- Analyzed product categories.
- Identified low-stock products.
- Performed duplicate checks.

## Project Results

- 194 products extracted.
- 208 users extracted.
- 208 carts extracted.
- 800 records in the Gold table.
- 10 columns in the Gold table.
## Project Screenshots
### Data Pipeline

![Bronze Products](screenshots/bronze_products.png)

![Silver Products](screenshots/silver_products.png)

![Gold Table](screenshots/gold_ecommerce.png)

### SQL Analytics

![Country Analysis](screenshots/sql_country_analysis.png)

![Top 5 Products](screenshots/top_5_products.png)

![Top 5 Cities](screenshots/top_5_cities.png)

![Top 5 Categories](screenshots/top_5_categories.png)

![Average Age by Country](screenshots/average_age_by_country.png)

![Total Carts and Quantity](screenshots/total_carts_quantity.png)

![Top 10 Users](screenshots/top_10_users.png)

![Duplicate Cart Products](screenshots/duplicate_cart_products.png)

![Top 10 Average Price](screenshots/top_10_average_price.png)

![Cart Value by City](screenshots/total_cart_value_by_city.png)

![Lowest Stock Products](screenshots/lowest_stock_products.png)

![Table Record Counts](screenshots/table_record_counts.png)

## Author

Lokesh