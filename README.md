# 📊 Stakeholder Insights and Performance Dashboard
> **MCA Final Year Project | Data Analytics & Business Intelligence**

An end-to-end Business Intelligence project that transforms raw stakeholder business data into actionable insights using **Python, MySQL, Excel, and Power BI**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange?logo=mysql)
![PowerBI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Excel](https://img.shields.io/badge/Excel-Data%20Processing-green?logo=microsoft-excel)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 📌 Project Overview

This project builds a complete analytics pipeline to monitor and analyze stakeholder business performance across **15 major companies**, **5 regions**, and **4 years (2021–2024)**.

| Detail | Value |
|--------|-------|
| 📁 Dataset | 500 records × 28 columns |
| 🏢 Stakeholders | 15 Indian companies |
| 🗺️ Regions | North, South, East, West, Central |
| 📅 Time Period | 2021 – 2024 (Quarterly) |
| 📊 Dashboards | 6 interactive Power BI pages |
| 📐 KPIs | 20+ DAX measures |

---

## 🎯 Business Objective

> Transform raw stakeholder data into meaningful business insights using analytics and visualization techniques for better decision-making and performance monitoring.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.x** | Data generation, cleaning, transformation |
| **Pandas** | DataFrame operations, aggregation, imputation |
| **NumPy** | Numerical computation, random data generation |
| **OpenPyXL** | Excel file read/write |
| **MySQL 8.0** | Star Schema database, SQL analytics views |
| **MySQL Connector** | Python ↔ MySQL connectivity |
| **Microsoft Excel** | Pivot tables, intermediate exploration |
| **Power BI Desktop** | Interactive dashboards, DAX KPI measures |

---

## 📁 Project Structure

```
stakeholder-dashboard/
│
├── 01_generate_dataset.py       # Generate 500-row realistic dataset
├── 02_preprocess_data.py        # Clean, transform, export to Excel
├── 03_mysql_schema.sql          # Star Schema + 5 analytical SQL views
├── 04_load_to_mysql.py          # Load cleaned data into MySQL
├── 05_powerbi_dax_measures.dax  # 20+ DAX measures for Power BI
│
├── output/
│   ├── stakeholder_raw_data.xlsx      # Raw dataset (with noise)
│   └── stakeholder_cleaned_data.xlsx  # Cleaned dataset (5 sheets)
│
├── Stakeholder_Dashboard_Project_Report.docx  # Full project report
└── README.md
```

---

## 📊 Dashboard Modules

| # | Dashboard | Key Visuals |
|---|-----------|-------------|
| 1 | **Revenue Analysis** | Bar chart, Line chart, KPI cards |
| 2 | **Profitability Analysis** | Stacked bar, Scatter plot, KPI cards |
| 3 | **Premium Trend Analysis** | Area chart, Line chart, Donut |
| 4 | **Stakeholder Contribution** | Horizontal bar, Pie chart, Table |
| 5 | **Asset Distribution** | Treemap, Donut chart, Bar chart |
| 6 | **Regional Performance** | Map visual, Grouped bar, Slicers |

---

## 📐 KPIs Tracked

- ✅ Total Revenue
- ✅ Total Profit & Profit Ratio %
- ✅ Gross Margin %
- ✅ Premium Collection
- ✅ Stakeholder Contribution
- ✅ Total Assets & Net Asset Value
- ✅ Debt-to-Asset Ratio
- ✅ YoY Growth %
- ✅ Regional Revenue Share %
- ✅ Satisfaction Score

---

## 🚀 How to Run

### Step 1 — Install Dependencies
```bash
pip install pandas numpy openpyxl mysql-connector-python
```

### Step 2 — Generate & Clean Dataset
```bash
python 01_generate_dataset.py
python 02_preprocess_data.py
```

### Step 3 — Set Up MySQL Database
- Open MySQL Workbench
- Run `03_mysql_schema.sql` to create tables and views
- Update your DB password in `04_load_to_mysql.py` (line 16)
```bash
python 04_load_to_mysql.py
```

### Step 4 — Power BI Dashboard
1. Open **Power BI Desktop**
2. `Home → Get Data → Excel` → select `stakeholder_cleaned_data.xlsx`
3. Load all 5 sheets
4. Create **New Measures** by pasting from `05_powerbi_dax_measures.dax`
5. Build 6 dashboard pages as per the project report

---

## 🗃️ Database Schema (Star Schema)

```
         dim_time
             |
dim_region ──┤
             │
dim_stakeholder ── fact_performance ── dim_product
             │
         dim_manager
```

**Tables:** `fact_performance`, `dim_time`, `dim_region`, `dim_stakeholder`, `dim_sector`, `dim_product`, `dim_manager`

**Views:** `vw_revenue_by_period`, `vw_regional_performance`, `vw_stakeholder_contribution`, `vw_sector_profitability`, `vw_asset_distribution`

---

## 📈 Sample Insights

- 📍 **North region** leads in total revenue and asset base
- 💰 **South region** has the highest average profit margin (35%+)
- 🏦 **Banking & Finance** sector contributes 28%+ of total premiums
- 🚀 **IT & Software** shows highest profit margins (38–45%)
- 📉 **East region** has the fastest YoY growth rate (10.2%)

---

## 📄 Documentation

Full chapter-wise project report is included:
`Stakeholder_Dashboard_Project_Report.docx`

| Chapter | Topic |
|---------|-------|
| 1 | Introduction & Problem Statement |
| 2 | Technology Stack & Architecture |
| 3 | Dataset Design & Column Dictionary |
| 4 | Data Preprocessing Pipeline |
| 5 | MySQL Database Design |
| 6 | Power BI Dashboard Design |
| 7 | KPI Analysis & Business Insights |
| 8 | Implementation Guide |
| 9 | Conclusion & Future Scope |

---

## 🔮 Future Scope

- 🤖 Machine Learning for revenue prediction
- 🔴 Real-time streaming with Power BI DirectQuery
- ☁️ Cloud deployment on AWS RDS + Azure Power BI
- 📱 Mobile-optimized Power BI reports
- 🔔 Automated KPI threshold alerts

---

## 👨‍🎓 Academic Info

| Field | Details |
|-------|---------|
| Program | Master of Computer Applications (MCA) — Final Year |
| Subject | Data Analytics & Business Intelligence |
| Academic Year | 2024–25 |

---

## 📜 License

This project is submitted as an academic project for MCA Final Year. Free to use for learning and reference purposes.
