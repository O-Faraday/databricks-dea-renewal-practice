# Databricks Certified Data Engineer Associate — Renewal Exam practice repo

Ten small, hands-on tasks — each doable in under 30 minutes — mapped directly to objectives in the
[Databricks Certified Data Engineer Associate Renewal exam guide](https://www.databricks.com/learn/certification/data-engineer-associate)
(exam version as of Jun 15, 2026). Built for practice in **Databricks Free Edition** or a free trial
workspace.

All claims about specific Databricks behavior in these notebooks are grounded in docs.databricks.com —
see the doc link at the top of each notebook.

## Setup

1. **Push this repo to your own GitHub account:**
   ```bash
   cd databricks-dea-renewal-practice
   git init
   git add .
   git commit -m "Initial commit: DEA renewal practice tasks"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo-name>.git
   git push -u origin main
   ```
2. In your Databricks workspace: **Workspace → your user folder → Add → Git folder**, and paste your
   repo's URL. This imports the whole project, notebooks included, ready to run.
3. Work through the tasks in order — later tasks (5, 6, 9) reuse tables/volumes created in tasks 1 and 4.

## Task map

| # | Task | File(s) | Exam objective (Section) |
|---|------|---------|---------------------------|
| 1 | Load a CSV with `COPY INTO`, prove idempotency | `notebooks/01_copy_into.py` | 1 — Use COPY INTO for incremental file ingestion |
| 2 | Stream files with Auto Loader | `notebooks/02_auto_loader.py` | 1 — Use Auto Loader to incrementally ingest files |
| 3 | Browse/configure a Lakeflow Connect connector | `notebooks/03_lakeflow_connect_walkthrough.md` | 1 — Configure Lakeflow Connect for enterprise sources |
| 4 | Clean a messy bronze table into silver | `notebooks/04_bronze_to_silver_cleaning.py` | 2 — Data cleaning, nulls, standardizing types |
| 5 | Materialized view vs. streaming table vs. view | `notebooks/05_gold_layer_objects.sql` | 2 — Differentiate gold-layer objects |
| 6 | Build a job DAG with a conditional branch | `notebooks/06_jobs_dag/`, `06_jobs_dag_walkthrough.md` | 3 — Control flows (branching) in Lakeflow Jobs |
| 7 | Configure a file arrival trigger | `notebooks/07_file_arrival_trigger_walkthrough.md` | 3 — Schedules and triggers |
| 8 | Git folder: branch, commit, push, open a PR | `notebooks/08_git_pr_walkthrough.md` | 4 — Manage code with Git folders |
| 9 | Validate and deploy a Declarative Automation Bundle | `notebooks/09_bundle/`, `09_bundle_walkthrough.md` | 4 — CLI validate/deploy DABs |
| 10 | Liquid Clustering + inspect maintenance history | `notebooks/10_liquid_clustering_predictive_optimization.sql` | 5 — Liquid Clustering and Predictive Optimization |

## Not included

**Section 6 (Governance and Security)** — ABAC policies, column masking, and row-level security are
account/admin-level Unity Catalog features. I couldn't confirm from docs.databricks.com whether they're
fully available in a Free Edition workspace's single-metastore setup, so no hands-on task for that section
is included here. If you want to practice it hands-on, verify current availability at
https://docs.databricks.com/aws/en/getting-started/free-edition-limitations, or use a full free trial
workspace where account-admin access is guaranteed.

## Notes

- Notebooks use Databricks' notebook source format (`# Databricks notebook source` / `-- Databricks notebook source`
  headers with `COMMAND ----------` cell separators), so they import directly as native Databricks
  notebooks via a Git folder — no manual conversion needed.
- All notebooks default to catalog `main`, schema `dea_practice`. Change these two variables at the top of
  each notebook if you'd rather use a different catalog/schema.
- Tasks are independent enough to do out of order, except: task 5 depends on task 4's `customers_silver`
  table, task 6 depends on nothing but its own three helper notebooks, and task 7 reuses task 1's volume.
