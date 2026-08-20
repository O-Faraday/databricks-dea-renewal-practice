# Databricks notebook source
# MAGIC %md
# MAGIC ### Task C — alert/cleanup task
# MAGIC In the Jobs UI, set this task to depend on Task B with **`Run if: At least one failed`**.
# MAGIC It should only run when Task B fails — never when Task B succeeds.

# COMMAND ----------

print("ALERT: upstream task failed. This is where you'd send a Slack/email notification in a real pipeline.")
