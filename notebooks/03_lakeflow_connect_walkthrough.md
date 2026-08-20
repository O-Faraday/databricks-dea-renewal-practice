# 03 · Lakeflow Connect walkthrough

**Exam objective:** Section 1 — *Configure Lakeflow Connect to reliably ingest data from diverse enterprise sources into Unity Catalog-governed tables.*

This one is UI-driven, not notebook-driven — Lakeflow Connect managed connectors are configured through the
workspace UI, not code. There's nothing to import here; follow these steps directly in your workspace.

Docs: https://docs.databricks.com/aws/en/ingestion/overview

## Steps (~15–20 min)

1. In the left sidebar, go to **Data Ingestion** (sometimes under **+ New > Data ingestion**).
2. Browse the list of managed connectors (Salesforce, Workday, SQL Server, SharePoint, Google Drive, etc.).
   You don't need live credentials to a real SaaS account to complete this task — the goal is to see the
   configuration surface, not necessarily finish a live sync.
3. Pick any connector and start its setup wizard. Note what it asks for at each step:
   - Source connection details (auth type, host, credentials)
   - Which objects/tables to ingest
   - Destination catalog/schema in Unity Catalog
   - Schema evolution mode (e.g. `addNewColumns`, `rescue`, `failOnNewColumns`)
   - Sync frequency / schedule
4. If you have access to a real source (e.g. a free-tier Salesforce dev org), go ahead and complete the
   connection and let it run one sync.
5. **Write down, in your own words:** which of the six Section 1 objectives does this connector satisfy
   that `COPY INTO` and Auto Loader do *not*? (Hint: think about governance, low-code setup, and named
   enterprise sources vs. raw files.)

## What to look for

- The wizard handles authentication and pagination for you — compare this mentally to what a hand-written
  REST client notebook (task 3 in the exam guide's ingestion objectives) would require you to build yourself.
- Notice the schema evolution mode setting — this is the same concept tested in the exam's sample Question 2.
