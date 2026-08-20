-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 05 · Gold-layer objects: materialized view vs. streaming table
-- MAGIC **Exam objective:** Section 2 — *Differentiate Gold-layer objects in Unity Catalog (materialized views, views, streaming tables, regular tables) and their use for BI/analytics.*
-- MAGIC
-- MAGIC **Goal:** build both a materialized view and a streaming table off the same silver table (from notebook 04),
-- MAGIC insert a new row upstream, and observe how/when each one reflects the change.
-- MAGIC
-- MAGIC Docs: https://docs.databricks.com/aws/en/views/materialized

-- COMMAND ----------

USE CATALOG main;
USE SCHEMA dea_practice;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 1. Create a materialized view
-- MAGIC This precomputes and stores the aggregation. It refreshes on a schedule/trigger, not on every query.

-- COMMAND ----------

CREATE OR REPLACE MATERIALIZED VIEW customers_status_summary_mv AS
SELECT status_clean, COUNT(*) AS customer_count, SUM(amount_clean) AS total_amount
FROM customers_silver
GROUP BY status_clean;

SELECT * FROM customers_status_summary_mv;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 2. Create a plain (non-materialized) view for comparison
-- MAGIC This recomputes the query every single time it's queried — no stored data, always fresh.

-- COMMAND ----------

CREATE OR REPLACE VIEW customers_status_summary_view AS
SELECT status_clean, COUNT(*) AS customer_count, SUM(amount_clean) AS total_amount
FROM customers_silver
GROUP BY status_clean;

SELECT * FROM customers_status_summary_view;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 3. Insert a new row into the silver table and compare
-- MAGIC After this insert, re-query both objects above.
-- MAGIC - The plain **view** should immediately reflect the new row (it recomputes every time).
-- MAGIC - The **materialized view** will *not* reflect it until it's refreshed — run `REFRESH MATERIALIZED VIEW` below.

-- COMMAND ----------

INSERT INTO customers_silver VALUES (5, DATE'2024-02-01', 500.0, false, 'active');

-- COMMAND ----------

SELECT * FROM customers_status_summary_view;   -- should already include the new row

-- COMMAND ----------

SELECT * FROM customers_status_summary_mv;     -- likely stale until refreshed

-- COMMAND ----------

REFRESH MATERIALIZED VIEW customers_status_summary_mv;
SELECT * FROM customers_status_summary_mv;     -- now up to date

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 4. (Optional, if your workspace supports it) Streaming table via SQL
-- MAGIC A streaming table is designed for continuous, incremental processing of new records as they arrive,
-- MAGIC rather than being refreshed on a schedule. If `CREATE STREAMING TABLE` isn't available directly on
-- MAGIC your SQL warehouse, this pattern is normally built inside a Lakeflow pipeline instead — see the
-- MAGIC Lakeflow pipelines UI to try it there.

-- COMMAND ----------

-- CREATE OR REFRESH STREAMING TABLE customers_silver_stream
-- AS SELECT * FROM STREAM customers_bronze;
