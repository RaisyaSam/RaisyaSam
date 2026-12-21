# Hi, I’m Raisya Sam.

I’m a **Data Engineer based in Malaysia**. I build pipelines for financial data, from the first file landing in storage to the figures a team signs off at day’s end.

When a pipeline finishes successfully, my next question is usually *what did the checks actually prove?*

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/night.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/day.svg">
  <img src="assets/still.svg" width="720" alt="Raisya watches a payment move from source through ingestion and transformation. A failed record returns from quarantine for validation before entering the warehouse.">
</picture>

[SettleTrace](https://github.com/RaisyaSam/SettleTrace) · [AeroFlow](https://github.com/RaisyaSam/AeroFlow) · [Coingecko](https://github.com/RaisyaSam/Coingecko)

## The RM0.00 Mystery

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

## Selected work

**[SettleTrace](https://github.com/RaisyaSam/SettleTrace)** · Financial reconciliation\
I built a synthetic banking platform to trace missing payments across gateway, settlement and ledger records. The tricky part was distinguishing a replayed file from a genuinely duplicated payout. I use file checksums for one and payment references for the other.

[Reconciliation SQL](https://github.com/RaisyaSam/SettleTrace/blob/main/reconciliation/check.sql) · [Incident playbook](https://github.com/RaisyaSam/SettleTrace/blob/main/docs/incidents/README.md) · [Airflow and MinIO test runs](https://github.com/RaisyaSam/SettleTrace/actions/workflows/validate.yml)

**[AeroFlow](https://github.com/RaisyaSam/AeroFlow)** · Distributed aviation analytics\
Two synthetic datasets each contain 200 boardings. One covers two flights, the other three. I built a Scala and Apache Spark pipeline that counts flights from operating records so a late passenger manifest can change the load without changing the flight count.

On a two-worker Docker cluster, I traced 854,423 shuffle records to one reducer. Broadcasting a nine-row airport lookup cut the median join time from **1,258 ms to 682 ms** in that experiment.

[View the flight network](https://github.com/RaisyaSam/AeroFlow/blob/main/screenshots/network.png) · [Inspect the Spark benchmark](https://github.com/RaisyaSam/AeroFlow/blob/main/docs/performance/README.md) · [Replay an Iceberg correction](https://github.com/RaisyaSam/AeroFlow/blob/main/docs/iceberg.md)

**[Coingecko](https://github.com/RaisyaSam/Coingecko)** · Market data\
How do you compare Bitcoin with assets that take weekends off? I use Python to ingest prices from CoinGecko and Massive, keep the history in Parquet and model returns, volatility and correlations in DuckDB. The choice of trading dates matters as much as the formula.

## How I work

| Stage | Engineering decisions |
| :--- | :--- |
| Ingest | Schedule batch and incremental loads with Apache Airflow. Retain source files in AWS S3 for replay. |
| Model | Use Python, SQL, Apache Spark and dbt to turn source records into Snowflake models with a clear grain. |
| Verify | Test completeness, reconcile individual payments and monitor freshness. Run automated checks in CI/CD. |
| Recover | Isolate the affected dates, automate the backfill and compare results before releasing the correction. |

<details>
<summary><code>SELECT * FROM raisya</code></summary>

```sql
SELECT 'Which check would have caught this yesterday?' AS next_question;
```

</details>

[More work on GitHub](https://github.com/RaisyaSam?tab=repositories) · [Discuss a reconciliation case](https://github.com/RaisyaSam/SettleTrace/issues)
