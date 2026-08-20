# 06 · Lakeflow Jobs: DAG with a conditional branch

**Exam objective:** Section 3 — *Implement control flows (task retries, branching, looping) using Lakeflow Jobs to orchestrate multi-step data workflows.*

Uses the three tiny notebooks in `06_jobs_dag/`: `task_a.py`, `task_b_fails.py`, `task_c_alert.py`.

## Steps (~15 min)

1. Import all three notebooks into your workspace (or open them directly from this Git folder).
2. Create a new Lakeflow Job.
3. Add **Task A** → runs `task_a.py`. No dependencies.
4. Add **Task B** → runs `task_b_fails.py`. Depends on Task A, `Run if: All succeeded` (the default).
5. Add **Task C** → runs `task_c_alert.py`. Depends on Task B, but change its **`Run if`** condition to
   **`At least one failed`**.
6. Run the job.

## What you should observe

- Task A succeeds.
- Task B fails (on purpose).
- Task C **runs anyway** — because its `Run if` condition is specifically looking for an upstream failure.
- Try using **Repair Run** on the failed run: it should let you re-execute only Task B (and anything
  downstream of it) without re-running Task A.

## Follow-up experiment

Change Task C's `Run if` condition back to the default (`All succeeded`) and re-run the job. This time
Task C should be **skipped**, since Task B failed. This is the exact distinction tested in several exam
sample questions around branching behavior.
