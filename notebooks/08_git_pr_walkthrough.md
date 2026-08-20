# 08 · Git folders: branch, commit, push, pull request

**Exam objective:** Section 4 — *Manage code in Databricks workspace UI using Git Folders: create/switch branches, commit, push, and open pull requests.*

Docs: https://docs.databricks.com/aws/repos and https://docs.databricks.com/aws/repos/repos-setup

## Prerequisites

- A GitHub (or GitLab/Azure DevOps/Bitbucket) account.
- This repo pushed to your own GitHub account (see the root `README.md` for how to do that).
- A Git credential configured in Databricks: **Settings → Linked accounts → Git integration**.

## Steps (~15 min)

1. In the Databricks workspace, go to **Workspace → your user folder → Add → Git folder**, and clone this
   repo's GitHub URL.
2. Inside the Git folder dialog, click **Create branch**, name it e.g. `practice-branch`.
3. Open `notebooks/01_copy_into.py` inside the Git folder and make a trivial edit (e.g. change the sample
   CSV data).
4. Open the Git dialog again → you should see the change listed as a diff. Add a commit message, click
   **Commit & Push**.
5. Databricks will show a banner/link to create a pull request on your Git provider — click it.
6. On GitHub, finish creating the pull request, then merge it into `main`.

## What to notice

- Databricks never merges the pull request for you — that step always happens on the Git provider's site,
  which is exactly the distinction tested by several exam questions on this objective.
- If you don't have write access to `main`, this branch → PR → merge flow is the *required* path, not just
  a nice-to-have.
