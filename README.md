# Hi, I'm Raisya Sam.

I'm a **Data Engineer based in Malaysia**. I build data pipelines, design data models and automate the workflows that keep cloud data warehouses up to date.

I use Python and SQL for data processing, Apache Spark for distributed workloads and Airflow for orchestration. I build and test models in Snowflake with dbt.

When I design a pipeline, I ask myself, *What happens if yesterday’s batch runs twice?* That question shapes how I choose record keys, handle late data and recover a single day without rebuilding the entire warehouse.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/night.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/day.svg">
  <img src="assets/still.svg" width="720" alt="Raisya follows a record through ingestion and transformation. After a failed check, the record is quarantined, corrected and validated before it reaches the warehouse.">
</picture>

## Selected engineering projects

I built these personal projects to explore how different systems handle late, duplicated or missing data.

**[AeroFlow](https://github.com/RaisyaSam/AeroFlow) · Spark optimisation and aviation lakehouse design**

Two synthetic datasets each contain 200 boardings. One covers two flights, the other three. My Scala and Spark pipeline counts flights from operating records and updates passenger journeys incrementally in Apache Iceberg.

**[SettleTrace](https://github.com/RaisyaSam/SettleTrace) · Reconciliation and recovery**

In this banking simulation, file checksums identify repeat deliveries and payment references reveal duplicate payouts. I automated the checks and recovery workflow so a corrected batch can be replayed safely.

**[Coingecko](https://github.com/RaisyaSam/Coingecko) · API ingestion and time-series modelling**

I use Python to collect daily prices from the CoinGecko and Massive APIs, store the history in Parquet and model returns, volatility and correlations in DuckDB.

**[Awesome Data Engineering Incidents](https://github.com/RaisyaSam/awesome-data-engineering-incidents) · Troubleshooting and recovery**

I built 12 interactive labs around data failures in retail, aviation and other industries. In one simulation, Airflow reports success and all four sales files arrive, yet 250 records are missing. [Take the on-call shift](https://raisyasam.github.io/awesome-data-engineering-incidents/#on-call) to investigate the gap, then run SQL in your browser to verify the recovery.

## Technical expertise

In my work with financial data, I schedule incremental loads with Airflow, retain source files in S3 for replay and check completeness before releasing a backfill.

- **Languages and processing** — Python, SQL, Scala and Apache Spark
- **Data platforms and storage** — Snowflake, AWS S3, DuckDB and Parquet
- **Transformation and orchestration** — ETL and ELT pipelines, dbt and Apache Airflow
- **Data architecture** — Dimensional modelling, data warehousing, incremental processing and distributed systems
- **Reliability and engineering** — Validation, observability, automated testing, performance optimisation, recovery, Git, Docker and CI/CD

## Engineering Investigations

<details>
<summary>Why did one Spark task take longer than the rest?</summary>

In AeroFlow, a late passenger manifest can change the load without changing the flight count. In a separate performance test, I looked at how one busy hub affected a join between passenger events and airport records.

Of a million synthetic passenger events, 854,422 originated in Kuala Lumpur. Spark grouped them by origin, sending all of them and one airport record to the same reducer. Four of the eight reducers received no records.

That left one task with 854,423 shuffle records. Broadcasting the nine-row airport lookup to both workers cut the median join time from **1,258 ms to 682 ms** in this two-worker Docker experiment.

[View the flight network](https://github.com/RaisyaSam/AeroFlow/blob/main/screenshots/network.png) · [Inspect the Spark benchmark](https://github.com/RaisyaSam/AeroFlow/blob/main/docs/performance/README.md) · [Replay an Iceberg correction](https://github.com/RaisyaSam/AeroFlow/blob/main/docs/iceberg.md)

</details>

<details>
<summary>The RM0.00 Mystery — would you sign off on matching totals?</summary>

A synthetic day-end report from a Malaysian payment processor shows a **net difference of RM0.00**.

| Source | Count | Value |
| :--- | ---: | ---: |
| Bank | 10,000 | RM1,250,000 |
| Settlements | 10,000 | RM1,250,000 |

**Everything balances. Would you sign off on this report?**

<details>
<summary>01　Check the transaction count</summary>

There are 10,000 rows on each side. But a settlement reference identifies a payout. How many *distinct payment IDs* did the processor return?

</details>

<details>
<summary>02　Validate the total settlement amount</summary>

Both sides sum to 125,000,000 sen. The signed difference is **RM0.00**. An overpayment and a shortfall can still cancel each other out.

</details>

<details>
<summary>03　Inspect individual payment IDs</summary>

Only 9,999 distinct payment IDs came back. Here are the two rows worth tracing.

| Bank ID | Expected | Settlement references | Paid |
| --- | ---: | --- | ---: |
| P041 | RM125 | — | RM0 |
| P042 | RM125 | SP042, S-extra | RM250 |

</details>

<details>
<summary>04　Reveal the discrepancy</summary>

P041 never settled. P042 settled twice. Adding the magnitudes of −RM125 and +RM125 gives **RM250 in gross discrepancies**. The two errors need separate corrections before sign-off.

</details>

<details>
<summary>05　Read the SQL</summary>

I count payouts before joining so a second payout cannot double the expected amount. A full join also catches settlements with no bank record.

```sql
WITH paid AS (
  SELECT id, count(*) AS payouts, sum(sen) AS received
  FROM settlements GROUP BY id
)
SELECT id, coalesce(payouts, 0) AS payouts,
       coalesce(received, 0) - coalesce(sen, 0) AS delta_sen
FROM payments FULL OUTER JOIN paid USING (id)
WHERE payouts IS DISTINCT FROM 1 OR sen IS DISTINCT FROM received;
```

[Run this self-contained DuckDB example](investigation/case.sql) · [Replay the correction](investigation/recover.sql)

</details>

<details>
<summary>06　Recover the affected records</summary>

Keep the original delivery for audit. Confirm both references with the processor before changing the reporting copy. Replace the two affected IDs in one transaction, rerun the controls and replay the correction a second time.

[The test](investigation/check.py) requires 10,000 unique payouts and zero exceptions on both runs. This compact example has its own amounts. SettleTrace reproduces the same fault across a different mix of payments.

</details>

[Reconciliation SQL](https://github.com/RaisyaSam/SettleTrace/blob/main/reconciliation/check.sql) · [Incident playbook](https://github.com/RaisyaSam/SettleTrace/blob/main/docs/incidents/README.md) · [Airflow and MinIO test runs](https://github.com/RaisyaSam/SettleTrace/actions/workflows/validate.yml)

[Discuss a reconciliation case](https://github.com/RaisyaSam/SettleTrace/issues)

</details>

<details>
<summary>Do two returns dated Monday cover the same period?</summary>

Bitcoin trades through the weekend. A Monday return for a stock can span three days while Bitcoin’s covers just one. In Coingecko, I calculate each asset’s returns before joining by date. I check the trading calendar before interpreting the correlation.

[Read the calculations](https://github.com/RaisyaSam/Coingecko/blob/main/src/processing/metrics.py) · [Check the missing dates](https://github.com/RaisyaSam/Coingecko/blob/main/output/missing_days_by_asset.csv)

</details>

<details>
<summary><code>SELECT * FROM raisya</code></summary>

```sql
SELECT 'Which check would have caught this yesterday?' AS next_question;
```

</details>

## Currently exploring

I’m exploring how streaming systems handle events that arrive out of order. I’m also curious about how AI agents could help engineers trace failed jobs back to the source data.

## Connect with me

If you’ve tackled a similar problem, I’d like to hear what worked for you.

[Ask a question in GitHub Issues](https://github.com/RaisyaSam/RaisyaSam/issues) · [More work on GitHub](https://github.com/RaisyaSam?tab=repositories)
