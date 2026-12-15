# Audit record

base-commit: a517b901efa67e4e1913034be84164b9df7ba7ce
python-version: 3.12.3
suite-command: PYTHONPATH=src python3 -m unittest discover -s tests -v 2>&1
id-format: unittest-verbose
runs: 3
ci-command: context.yml: python3 scripts/check_context.py
ci-command: context.yml: python3 scripts/plan_preflight.py --all
ci-command: context.yml: python3 scripts/secret_guard.py --tracked
ci-command: context.yml: python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"
ci-command: controls.yml: python3 -m unittest discover -s tests -v
ci-command: controls.yml: python3 -m deterministic_controls check --root . --profile ci --format json --report "$RUNNER_TEMP/controls.json"
run-1-seconds: 19.4
run-1-exit: 0
run-1-ids: none
run-1-id-hash: none
run-2-seconds: 19.3
run-2-exit: 0
run-2-ids: none
run-2-id-hash: none
run-3-seconds: 19.3
run-3-exit: 0
run-3-ids: none
run-3-id-hash: none
report-split: yes
report-split-action: the Declare step writes the runner report to its own stream, with the same discovery and exit status
collect-refused: inventory does not match the suite summary: tests parsed 377, summary 381
collect-refused: inventory does not match the suite summary: tests parsed 377, summary 381
collect-refused: inventory does not match the suite summary: tests parsed 377, summary 381
median-seconds: 19.3
ids-equal: unknown
result: fail (ids not read)

## Notes

- The tool reports `report-split: yes` (exit 2). The suite log gives 377 parsed tests and a summary of 381. The ID lists were not read, so `ids-equal` is `unknown`. The step `f02-declare` stops on this.
- The first run used the command without `2>&1` and gave the same result (median 19.6 seconds). The second run, recorded here, merges stderr into stdout.
- Hosted CI runs all tests of `tests/` (job `controls`, step "Run the unit tests"). No test is left out of hosted CI.
- Commands that hosted CI runs and that the audit did not run on the host: the `context.yml` commands and the `controls.yml` command `deterministic_controls check`. The audit measures the unit-test suite only. The `secret_guard.py --range` command runs in pull requests only.
- Median time of the suite: 19.3 seconds.
- The scratch directory is the default temporary directory. Bash refused `mkdir` outside the worktree, so no `--scratch` was given.
