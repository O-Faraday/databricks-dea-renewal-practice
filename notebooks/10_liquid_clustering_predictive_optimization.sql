-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 10 · Liquid Clustering and Predictive Optimization
-- MAGIC **Exam objective:** Section 5 — *Identify the purpose and benefits of Liquid Clustering and predictive optimization as managed Delta Lake features.*
-- MAGIC
-- MAGIC Docs: https://docs.databricks.com/aws/en/tables/clustering and https://docs.databricks.com/aws/en/optimizations/predictive-optimization

-- COMMAND ----------

USE CATALOG main;
USE SCHEMA dea_practice;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 1. Create a table with automatic liquid clustering
-- MAGIC `CLUSTER BY AUTO` tells Delta Lake to pick and adapt clustering columns for you over time.

-- COMMAND ----------

CREATE OR REPLACE TABLE events_clustered (
  event_id BIGINT,
  user_id BIGINT,
  event_type STRING,
  event_ts TIMESTAMP
) CLUSTER BY AUTO;

-- COMMAND ----------

-- MAGIC %md Insert a batch of sample data.

-- COMMAND ----------

INSERT INTO events_clustered
SELECT
  id AS event_id,
  (id % 50) AS user_id,
  CASE WHEN id % 3 = 0 THEN 'click' WHEN id % 3 = 1 THEN 'view' ELSE 'purchase' END AS event_type,
  current_timestamp() AS event_ts
FROM range(1, 5000) AS t(id);

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 2. Run OPTIMIZE to trigger clustering
-- MAGIC Remember: liquid clustering does not re-cluster on every write. You (or Predictive Optimization) must
-- MAGIC run `OPTIMIZE` to actually apply it.

-- COMMAND ----------

OPTIMIZE events_clustered;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 3. Inspect table history
-- MAGIC Look for `OPTIMIZE` (and, if Predictive Optimization is enabled on your account, `VACUUM`/`ANALYZE`)
-- MAGIC operations in the history — these are the maintenance operations Predictive Optimization would normally
-- MAGIC run for you automatically.

-- COMMAND ----------

DESCRIBE HISTORY events_clustered;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 4. Check whether Predictive Optimization is enabled
-- MAGIC If you have account-admin access, check via **Catalog → your catalog → Settings** or the system
-- MAGIC tables. Free Edition accounts may have this managed automatically — see
-- MAGIC `docs.databricks.com/aws/en/optimizations/predictive-optimization` to verify your account's status,
-- MAGIC since I could not confirm Free Edition's specific default from this project alone.
