<div align="center">

# Hi, I'm Raisya 👋

**Data Engineering & Analytics**

Building reliable data pipelines and turning raw data into meaningful insights.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Scala](https://img.shields.io/badge/Scala-DC322F?style=flat-square&logo=scala&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-475569?style=flat-square)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat-square&logo=duckdb&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

</div>

---

### About me

I'm interested in the intersection of data engineering, analytics and financial markets. My projects explore how to collect, transform, validate and model data for reproducible analysis.

### Featured projects

#### [SettleTrace · Financial Data Reconciliation & Reliability](https://github.com/RaisyaSam/SettleTrace)

**10,000 payments. 10,000 settlements. RM0.00 net difference. Can the bank close the day?**

I built SettleTrace to investigate how payment errors can hide in matching totals. In this synthetic Malaysian banking simulation, one RM125 payment goes unsettled and another settles twice. Matching individual payment references reveals **RM250 in gross discrepancies**.

- Generate 100,000 synthetic payments per day across DuitNow, FPX, card and QR channels.
- Reconcile bank, gateway, settlement and ledger records using integer sen.
- Simulate ten incidents and replay corrected batches without duplicating payments.

[![SettleTrace dashboard showing one missing and one duplicate settlement](https://raw.githubusercontent.com/RaisyaSam/SettleTrace/main/screenshots/overview.png)](https://github.com/RaisyaSam/SettleTrace)

**Stack** · Python · SQL · Airflow · dbt · DuckDB · MinIO · Docker · Streamlit

[Explore the project](https://github.com/RaisyaSam/SettleTrace) · [Review the reconciliation SQL](https://github.com/RaisyaSam/SettleTrace/blob/main/reconciliation/check.sql) · [View CI results](https://github.com/RaisyaSam/SettleTrace/actions/workflows/validate.yml)


#### [Crypto vs. Traditional Assets Pipeline](https://github.com/RaisyaSam/Coingecko)

An end-to-end Python pipeline for comparing cryptocurrency and traditional financial assets.

- Ingests market data from CoinGecko and Massive APIs.
- Stores raw and processed datasets in Parquet and models analytics in DuckDB.
- Calculates returns, rolling volatility and correlations with Bitcoin.
- Validates data quality and supports repeatable loads and historical backfills.

**Stack:** Python · SQL · DuckDB · Parquet · REST APIs

### What I work with

| Data engineering | Analytics | Development |
| :--- | :--- | :--- |
| ETL pipelines | Financial metrics | Python |
| API ingestion | Exploratory analysis | Scala |
| Dimensional modeling | Time-series analysis | Git |
| Data quality & validation | SQL | GitHub |

### My approach

```text
Collect → Validate → Transform → Model → Analyze
```

<div align="center">

[Explore my repositories](https://github.com/RaisyaSam?tab=repositories)

</div>
