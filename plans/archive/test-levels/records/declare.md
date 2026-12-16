---
gist: "Read me when: you need the proof that the full test level of this repository is declared, passes on its head and keeps the test IDs of the audit."
---

# Declare record

runner-commit: 4f353ef18f656c9edae0e703148a8f85d02a75aa
validator: ok
full-level: passed
ids-equal-to-audit: yes
verdict: fresh

## Notes

- Checked head: `8d699f67aaed33989d906d3d0640777abc37d406` (tree `fc3b3f55cc73`).
- Validator: `python3 -I <runner>/lib/levels.py validate test-levels.toml` printed `levels: ok test-levels.toml`.
- Full level: `python3 -I <runner>/lib/checkpoint.py check . test-levels <scratch>/rt/test-levels <head> --level full` ended with `CHECK PASSED`.
- Command times: `check_context.py` 0.4 s, `plan_preflight.py --all` 0.0 s, `secret_guard.py --tracked` 0.3 s, unit tests (buffered report) 19.3 s, `deterministic_controls check` 0.3 s. Total 20.3 s.
- IDs: the base commit gives 381 IDs (hash `0f5ca0c25838b700`, same as the audit). The head gives 388. The 7 new IDs are the tests of `tests/test_levels_parity.py`. `suite_ids.py compare` exits 0 and prints `equal: 381 IDs before, 388 IDs after`.
- Verdict: `python3 -I <runner>/lib/evidence.py status . test-levels <scratch>/rt/test-levels` printed `verdict fresh` for the checked head.
- Report split: the audit found `report-split: yes`. The level uses the buffered report command with `PYTHONPATH=src` and `discover('tests', pattern='test*.py')`. The audit record is replaced with the audit of that command (381 IDs, three equal runs).
- Skipped: hosted CI on the exact head. Reason: it does not run here. Remaining risk: hosted CI could differ from the host. Next check: the pull-request workflows `context` and `controls` on the final head.
- Skipped: `secret_guard.py --range` is in `ci_only`. Reason: it runs in pull requests only and needs `BASE_SHA` and `HEAD_SHA`. Next check: the `context` workflow on the pull request.
- Known differences between the workflows and the level are in the docstring of `tests/test_levels_parity.py`.
