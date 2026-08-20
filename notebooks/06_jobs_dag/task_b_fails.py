# Databricks notebook source
# MAGIC %md
# MAGIC ### Task B — fails on purpose
# MAGIC This task deliberately raises an exception so you can observe `Run if` conditions on downstream tasks.
# MAGIC Set this task's dependency to Task A with `Run if: All succeeded` (the default).

# COMMAND ----------

raise Exception("Intentional failure for the Lakeflow Jobs branching exercise (task 06).")
