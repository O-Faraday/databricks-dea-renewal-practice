# Databricks notebook source
# MAGIC %md
# MAGIC # 04 · Bronze → silver data cleaning
# MAGIC **Exam objective:** Section 2 — *Apply data cleaning, reading bronze tables with PySpark/SQL (handle nulls, standardize data types), and write the results to silver tables.*
# MAGIC
# MAGIC **Goal:** create a deliberately messy bronze table (bad date formats, stray nulls), then clean it into a proper silver table.

# COMMAND ----------

from pyspark.sql import Row
from pyspark.sql.functions import col, coalesce, lit, to_date, when

catalog = "main"
schema = "dea_practice"
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")

# COMMAND ----------

# MAGIC %md Build a messy bronze table: mixed date formats, a null amount, inconsistent whitespace in a string column.

# COMMAND ----------

messy_rows = [
    Row(id=1, signup_date="2024-01-05", amount=100.0, status=" active"),
    Row(id=2, signup_date="01/06/2024", amount=None,  status="active "),
    Row(id=3, signup_date="2024.01.07", amount=250.0, status="ACTIVE"),
    Row(id=4, signup_date=None,         amount=80.0,  status="inactive"),
]

bronze_df = spark.createDataFrame(messy_rows)
bronze_df.write.mode("overwrite").saveAsTable(f"{catalog}.{schema}.customers_bronze")
display(spark.table(f"{catalog}.{schema}.customers_bronze"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Clean it
# MAGIC - Standardize `signup_date` into a real `DateType` (note: parsing three different formats is deliberately
# MAGIC   awkward here — in a real pipeline you'd usually push the source system to emit one consistent format).
# MAGIC - Apply an explicit null-handling strategy for `amount` rather than silently dropping or ignoring it —
# MAGIC   here we choose to impute 0 and flag it, which is one reasonable, explicit strategy among several.
# MAGIC - Trim and standardize `status` casing.

# COMMAND ----------

bronze_df = spark.table(f"{catalog}.{schema}.customers_bronze")

silver_df = (
    bronze_df
    .withColumn(
        "signup_date_clean",
        coalesce(
            to_date(col("signup_date"), "yyyy-MM-dd"),
            to_date(col("signup_date"), "MM/dd/yyyy"),
            to_date(col("signup_date"), "yyyy.MM.dd"),
        ),
    )
    .withColumn("amount_was_null", col("amount").isNull())
    .withColumn("amount_clean", coalesce(col("amount"), lit(0.0)))
    .withColumn("status_clean", when(col("status").isNotNull(), col("status")).otherwise(lit("unknown")))
)

# trim + lowercase status_clean using a plain expression (readable without extra imports)
from pyspark.sql.functions import trim, lower
silver_df = silver_df.withColumn("status_clean", lower(trim(col("status_clean"))))

silver_df = silver_df.select(
    "id", "signup_date_clean", "amount_clean", "amount_was_null", "status_clean"
)

silver_df.write.mode("overwrite").saveAsTable(f"{catalog}.{schema}.customers_silver")
display(spark.table(f"{catalog}.{schema}.customers_silver"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Check your work
# MAGIC - `signup_date_clean` should be a proper `date` type for every row except id=4 (which had a null source date).
# MAGIC - `amount_was_null` should be `true` only for id=2, and `amount_clean` should read `0.0` for that row.
# MAGIC - `status_clean` should read `active`/`inactive` consistently, with no stray whitespace or mixed case.

# COMMAND ----------

spark.table(f"{catalog}.{schema}.customers_silver").printSchema()
