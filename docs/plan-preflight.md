# Plan preflight

The plan preflight checks a plan before an agent runs it. The checker is `scripts/plan_preflight.py`. It is an exact copy of the pinned template file. Do not edit it.

## Check one plan

Run this command from the repository root:

```bash
python3 scripts/plan_preflight.py plans/<plan>
```

Replace `<plan>` with the name of the plan folder. The command exits with 0 when the plan is ready. It exits with a non-zero code and prints each finding when the plan is not ready.

## Check all plans

```bash
python3 scripts/plan_preflight.py --all
```

## CI

The workflow `.github/workflows/context.yml` runs the second command on each pull request and on each push to `main`. A finding fails the job.
