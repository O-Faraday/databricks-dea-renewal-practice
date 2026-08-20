# Databricks notebook source
# MAGIC %md
# MAGIC # 02 · Auto Loader
# MAGIC **Exam objective:** Section 1 — *Use Auto Loader to incrementally ingest files into Unity Catalog-governed Delta tables.*
# MAGIC
# MAGIC **Goal:** start a streaming Auto Loader job watching a volume folder, then drop a new file in and watch it get picked up automatically.
# MAGIC
# MAGIC Docs: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/

# COMMAND ----------

catalog = "main"
schema = "dea_practice"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.autoloader_source")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.autoloader_checkpoint")

source_path = f"/Volumes/{catalog}/{schema}/autoloader_source"
checkpoint_path = f"/Volumes/{catalog}/{schema}/autoloader_checkpoint/orders_stream"
target_table = f"{catalog}.{schema}.orders_streamed"

# COMMAND ----------

# MAGIC %md Drop one starter file before you start the stream.

# COMMAND ----------

dbutils.fs.put(f"{source_path}/batch_01.json", '{"id": 1, "event": "created"}\n{"id": 2, "event": "created"}', overwrite=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Start the Auto Loader stream
# MAGIC `cloudFiles.schemaLocation` lets Auto Loader track and evolve the inferred schema over time.
# MAGIC The `checkpointLocation` is what makes restarts safe — it tracks exactly which files have already been processed.

# COMMAND ----------

stream = (
    spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", checkpoint_path)
    .load(source_path)
    .writeStream
    .option("checkpointLocation", checkpoint_path)
    .trigger(availableNow=True)  # processes what's there now, then stops — good for a 30-min practice session
    .toTable(target_table)
)
stream.awaitTermination()

# COMMAND ----------

display(spark.table(target_table))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Now add a new file and re-run the stream
# MAGIC With `trigger(availableNow=True)`, each run processes whatever new files have landed since the last run, then stops.
# MAGIC A production pipeline would instead omit `trigger(availableNow=True)` (or use a continuous trigger via Lakeflow Jobs) to keep running indefinitely.

# COMMAND ----------

dbutils.fs.put(f"{source_path}/batch_02.json", '{"id": 3, "event": "created"}', overwrite=True)

# COMMAND ----------

# MAGIC %md Re-run the "Start the Auto Loader stream" cell above, then re-display the table below. Only the new row should have been added.

# COMMAND ----------

display(spark.table(target_table))
