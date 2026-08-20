# 09 · Declarative Automation Bundle: validate and deploy

**Exam objective:** Section 4 — *Use the Databricks CLI to validate and deploy Declarative Automation Bundles (DABs).*

Uses `09_bundle/databricks.yml` and `09_bundle/hello.py`.

Docs: https://docs.databricks.com/aws/en/dev-tools/bundles/settings

## Prerequisites

- The [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/install) installed locally, or use
  the built-in terminal in the Databricks workspace if your edition includes one.
- CLI authenticated to your workspace (`databricks auth login`).

## Steps (~15 min)

1. `cd` into `notebooks/09_bundle/`.
2. Run:
   ```bash
   databricks bundle validate
   ```
   This checks the YAML for errors without deploying anything. Fix any errors it reports before continuing.
3. Deploy it:
   ```bash
   databricks bundle deploy -t dev
   ```
4. Confirm the job appears in your workspace's Jobs UI, named `hello_job`.
5. Run it directly from the CLI:
   ```bash
   databricks bundle run -t dev hello_job
   ```
6. Check the job's output — it should print `Hello from a Declarative Automation Bundle deployment!`.

## What to notice

- `validate` never touches your workspace — it's a pure local/config check. `deploy` is what actually
  creates resources.
- The `-t dev` flag selects the target; since `dev` is marked `default: true` here, you could omit it and
  get the same result — but get in the habit of specifying it explicitly, since a real bundle will usually
  have both `dev` and `prod` targets.
