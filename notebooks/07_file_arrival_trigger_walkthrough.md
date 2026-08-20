# 07 · File arrival trigger

**Exam objective:** Section 3 — *Configure Lakeflow Jobs schedules and triggers, including scheduled, file arrival, table update, and continuous triggers.*

Reuses the `orders_bronze` table/volume setup from notebook 01 — run that notebook first if you haven't.

## Steps (~10 min)

1. Create a new Lakeflow Job with a single task that runs `01_copy_into.py` (or any notebook that reads
   from `/Volumes/main/dea_practice/landing`).
2. Open the job's **Schedules & Triggers** settings.
3. Add a trigger of type **File arrival**, pointed at `/Volumes/main/dea_practice/landing`.
4. Save, and confirm the job shows as "waiting for file arrival" rather than on a fixed schedule.
5. In a notebook or the Catalog Explorer UI, upload/write a new file into that volume path.
6. Watch the Jobs UI — a run should start automatically within a couple of minutes, without you clicking
   "Run now".

## What to notice

- Compare this to a **scheduled (cron) trigger** — a schedule trigger fires on a timer regardless of
  whether new data actually arrived; a file arrival trigger fires only when something changed. This is the
  distinction the exam guide's Section 3 objective is testing.
