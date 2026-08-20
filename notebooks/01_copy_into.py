# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 01 · COPY INTO
# MAGIC **Exam objective:** Section 1 — *Use COPY INTO to perform incremental file ingestion from cloud object storage into Unity Catalog-governed Delta tables.*
# MAGIC
# MAGIC **Goal:** load a CSV into a bronze table with `COPY INTO`, then re-run the same statement and prove it's idempotent (no duplicate rows).
# MAGIC
# MAGIC Docs: https://docs.databricks.com/aws/en/ingestion/copy-into/

# COMMAND ----------

catalog = "demo"
schema = "dea_practice"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.landing")

# COMMAND ----------

# MAGIC %md Create a small sample CSV file in the landing volume — this stands in for a file a source system would drop into cloud storage.

# COMMAND ----------

sample_csv = "id,name,amount\n1,Alice,100\n2,Bob,200\n3,Carla,150\n"
dbutils.fs.put(f"/Volumes/{catalog}/{schema}/landing/orders_03.csv", sample_csv, overwrite=True)

# COMMAND ----------

spark.sql(f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.orders_bronze (
  id INT,
  name STRING,
  amount DOUBLE
)
""")

# COMMAND ----------

# MAGIC %md Run the load. Note the row count after this first run.

# COMMAND ----------

spark.sql(f"""
COPY INTO {catalog}.{schema}.orders_bronze
FROM (
  SELECT
    CAST(id AS INT) AS id,
    name,
    CAST(amount AS DOUBLE) AS amount
  FROM '/Volumes/{catalog}/{schema}/landing/'
)
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true')
""")

display(spark.table(f"{catalog}.{schema}.orders_bronze"))
print("Row count:", spark.table(f"{catalog}.{schema}.orders_bronze").count())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Now prove idempotency
# MAGIC Re-run the exact same `COPY INTO` cell above (scroll up and re-run it), then re-run the count below.
# MAGIC The row count should be **unchanged** — `COPY INTO` tracks which files it has already loaded and skips them.

# COMMAND ----------

print("Row count after re-run:", spark.table(f"{catalog}.{schema}.orders_bronze").count())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Bonus: add a genuinely new file and reload
# MAGIC This time row count *should* increase, since it's a new, previously-unseen file.

# COMMAND ----------

sample_csv_2 = "id,name,amount\n4,Deshawn,300\n"
dbutils.fs.put(f"/Volumes/{catalog}/{schema}/landing/orders_02.csv", sample_csv_2, overwrite=True)

spark.sql(f"""
COPY INTO {catalog}.{schema}.orders_bronze
FROM (
  SELECT
    CAST(id AS INT) AS id,
    name,
    CAST(amount AS DOUBLE) AS amount
  FROM '/Volumes/{catalog}/{schema}/landing/'
)
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true')
""")

print("Row count after adding a new file:", spark.table(f"{catalog}.{schema}.orders_bronze").count())