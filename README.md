# 🛒 RetailIQ — End-to-End Retail Analytics Data Pipeline

> A production-style ETL pipeline built with PySpark, Apache Airflow, Delta Lake, and Streamlit for real-time retail business intelligence.

---

## 📌 Project Overview

RetailIQ is a scalable **data engineering project** that simulates a real-world retail analytics platform. It ingests raw customer, product, and sales data, transforms it through a star schema model, stores it reliably using Delta Lake, and exposes insights via an interactive Streamlit dashboard.

---

## 🏗️ Architecture

```
Raw Data (CSV/JSON)
        │
        ▼
  Apache Airflow (Orchestration)
        │
        ▼
  PySpark (ETL Transformations)
        │
        ▼
  Delta Lake (Reliable Storage - ACID)
        │
        ▼
  PostgreSQL (Serving Layer)
        │
        ▼
  Streamlit Dashboard (Visualization)
```

---

## 🗂️ Project Structure

```
RetailIQ/
├── dags/
│   └── retail_etl_dag.py          # Airflow DAG definition
├── src/
│   ├── extract/
│   │   └── data_loader.py         # Raw data ingestion
│   ├── transform/
│   │   ├── clean_customers.py     # Customer data cleaning
│   │   ├── clean_products.py      # Product data cleaning
│   │   └── clean_sales.py         # Sales data transformation
│   ├── load/
│   │   └── delta_writer.py        # Delta Lake writer
│   └── models/
│       ├── fact_sales.py          # Fact table builder
│       ├── dim_customer.py        # Customer dimension
│       └── dim_product.py         # Product dimension
├── dashboard/
│   └── app.py                     # Streamlit dashboard
├── data/
│   ├── raw/                       # Raw input datasets
│   └── processed/                 # Delta Lake tables
├── config/
│   └── config.yaml                # Project configuration
├── tests/
│   ├── test_transform.py
│   └── test_load.py
├── requirements.txt
├── .gitignore
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Ingestion | PySpark, Apache Airflow |
| Transformation | PySpark DataFrames |
| Storage | Delta Lake, PostgreSQL |
| Orchestration | Apache Airflow |
| Visualization | Streamlit |
| Platform | Databricks (optional) |

---

## 📊 Data Model — Star Schema

```
                  ┌─────────────────┐
                  │   dim_customer  │
                  │─────────────────│
                  │ customer_id (PK)│
                  │ name            │
                  │ city            │
                  │ segment         │
                  └────────┬────────┘
                           │
┌─────────────┐   ┌────────▼────────┐   ┌──────────────────┐
│ dim_product │   │   fact_sales    │   │  dim_date        │
│─────────────│   │─────────────────│   │──────────────────│
│ product_id  │◄──│ sale_id (PK)    │──►│ date_id (PK)     │
│ product_name│   │ customer_id (FK)│   │ date             │
│ category    │   │ product_id (FK) │   │ month            │
│ price       │   │ date_id (FK)    │   │ quarter          │
└─────────────┘   │ quantity        │   │ year             │
                  │ revenue         │   └──────────────────┘
                  │ discount        │
                  └─────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Apache Spark 3.3+
- Apache Airflow 2.6+
- PostgreSQL 14+
- Docker & Docker Compose (recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/RetailIQ.git
cd RetailIQ

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running with Docker

```bash
docker-compose up -d
```

### Running Airflow DAG

```bash
# Initialize Airflow DB
airflow db init

# Start scheduler and webserver
airflow scheduler &
airflow webserver --port 8080

# Trigger DAG
airflow dags trigger retail_etl_dag
```

### Running the Dashboard

```bash
streamlit run dashboard/app.py
```

---

## 📈 Dashboard Features

- **Revenue Trends** — Monthly and quarterly revenue visualization
- **Top-Selling Products** — Bar charts with category breakdown
- **Customer Segmentation** — RFM-based segment analysis
- **Regional Sales Insights** — Geographic distribution of sales
- **KPI Cards** — Total revenue, orders, AOV, top region

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 🔑 Key Highlights

- ✅ End-to-end ETL orchestrated with **Apache Airflow** DAGs
- ✅ **Star schema** optimized for multi-dimensional OLAP queries
- ✅ **Delta Lake** with ACID transactions for fault-tolerant storage
- ✅ **PySpark** transformations for scalable batch processing
- ✅ Interactive **Streamlit** dashboard for business stakeholders

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

**Kishoor** — B.Tech AI & Data Science, Chennai Institute of Technology  
[LinkedIn](https://linkedin.com/in/your-profile) • [GitHub](https://github.com/your-username)
