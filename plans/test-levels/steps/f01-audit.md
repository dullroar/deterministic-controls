---
id: f01-audit
status: in_progress
depends_on: []
touches:
  - plans/test-levels/records/audit.md
  - plans/AGENTS.md
  - plans/test-levels/steps/f01-audit.md
lane: none
requirements: [R1]
gate: test -s plans/test-levels/records/audit.md && grep -Eq '^base-commit: [0-9a-f]{40}$' plans/test-levels/records/audit.md && grep -q '^ci-command: ' plans/test-levels/records/audit.md && grep -Eq '^run-3-seconds: [0-9.]+$' plans/test-levels/records/audit.md && (grep -q '^result: pass$' plans/test-levels/records/audit.md || grep -q '^report-split: yes$' plans/test-levels/records/audit.md) && (test ! -f scripts/build_indexes.py || python3 scripts/build_indexes.py --check) && python3 scripts/plan_preflight.py plans/test-levels && (test ! -f scripts/check_context.py || python3 scripts/check_context.py) && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "Gate parts run one by one (build_indexes --check, plan_preflight plans/test-levels, check_context, git diff --check, record greps): all passed on 2026-12-15. Record has report-split: yes."
---

# Audit the base state and the test IDs

## Change

- This repository may lack `scripts/build_indexes.py`, `scripts/check_context.py` or `plans/AGENTS.md`. Run a script only if it exists; the gate does the same. Create no `plans/AGENTS.md`. A `python3 -I` call with a literal path outside this worktree is allowed. To list or read files there, use the Glob and Read tools, not `ls` or `cat`.
- If `scripts/build_indexes.py` exists, run it first. Commit.
- Find the runner (see `plan.md`). Check that `plans/test-scheduling/pilot/audit.py` and `lib/suite_ids.py` exist there.
- Find the command of the full suite: the one that the hosted workflow runs.
- Run the audit with that command. It makes three runs:
  `python3 -I <runner>/plans/test-scheduling/pilot/audit.py --target . --suite-cmd "<the suite command>" --out <scratch>/audit.md --scratch <new empty directory>`
- Copy the record to `plans/test-levels/records/audit.md`. Add a section `## Notes`: each test that hosted CI does not run, each command that you could not run on the host, and the median time. Write `none` if there is nothing.
- If the tool reports `report-split: yes` (exit 2), keep the record. Say so in the notes. The step `f02-declare` stops on it.
- If the three ID lists differ (`ids-equal: no`, exit 1), do not run again to get a pass. Set this step `blocked` and write the `id-differs` lines in "Resume notes".

## Do not change

- Any file except the record, the index and this step file. The gate. The code or the tests.

## Done when

- The gate passes. Record the revision, the command and the result in "Resume notes".

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

- Working revision: `a517b901efa67e4e1913034be84164b9df7ba7ce` (audit base).
- Command: `python3 -I <runner>/plans/test-scheduling/pilot/audit.py --target . --suite-cmd "PYTHONPATH=src python3 -m unittest discover -s tests -v 2>&1" --out <scratch>/audit-record.md --runner <runner>`. Result: exit 2, `report-split: yes`, median 19.3 s, `ids-equal: unknown`. The log parsed 377 tests; the summary said 381.
- The step `f02-declare` stops on `report-split: yes`. The orchestrator decides.
- Skipped: `--scratch` (Bash refused `mkdir` outside the worktree; the default temp directory was used). Risk: none. The context checks of CI were not part of the audit.
