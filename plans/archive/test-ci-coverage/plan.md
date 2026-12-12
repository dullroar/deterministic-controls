---
gist: "Read me when: you need to shorten the deterministic-controls test gate and preserve coverage."
---

# Control profiles, fixtures and adoption gates

Reduce repeated parsing, fixture construction and equivalent assertions where the measurements support it. Preserve the existing full test and release paths. The [goal](goal.md) specifies what must pass.

## Baseline at d84bfd29d21f7cb221cab393cc865c6b03c14f24

Default branch `main`. These entries come from the tracked tree. Confirm branch protection, exact checks, timings and the complete local inventory in step 01.

- [.github/workflows/context.yml](../../../.github/workflows/context.yml) runs on pull_request, push with jobs check. Entry points include `python3 scripts/check_context.py`, `python3 scripts/plan_preflight.py --all`, `python3 scripts/secret_guard.py --tracked`, `python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"`.
- [.github/workflows/controls.yml](../../../.github/workflows/controls.yml) runs on pull_request, push, workflow_dispatch with jobs controls.

Trace the CI profile through the config, registry, check and report paths in `src/deterministic_controls/`. Count repeated TOML reads, Markdown/front matter reads and inventory subprocesses per candidate. Reuse a snapshot within a run where rules examine the same tree. Compare overlapping fixture assertions under `tests/` with real consumer fixtures.

Keep valid and invalid configurations, tracked versus worktree views, negative fixtures, mutation and metamorphic checks, versioned pins, CLI exit/report contracts, and adoption parity. Keep standalone context and required CI checks distinct until their full evidence matches.

## Steps

| Step | Evidence | Depends on |
| --- | --- | --- |
| [01-baseline](steps/01-baseline.md) | Test inventory, timing and candidate duplicate list | None |
| [02-reuse](steps/02-reuse.md) | Assertion map, parser counts and fixture isolation | 01-baseline |
| [03-guidance](steps/03-guidance.md) | Maintenance instructions and review decisions | 02-reuse |
| [04-verify](steps/04-verify.md) | Coverage, workflow parity and full gate results | 03-guidance |

## References

- [Ralph runner efficiency](https://github.com/dullroar/ralph-looper/pull/29) and [template efficiency](https://github.com/dullroar/repo-template/pull/13) show fixture reuse, full discovery and verification on the exact candidate.
- [LOS performance](https://github.com/dullroar/reg-driven-los-poc/pull/12) describes the baseline, assertion map and common gate. `compliance_poc` local commit `94da1e6b6530eb492391865dff952a411560dfc6` is the source prototype for counting parses, protecting mutations and refreshing changed input.
- [Ralph review workflow](https://github.com/dullroar/ralph-looper/pull/28) and [template guidance](https://github.com/dullroar/repo-template/pull/12) describe the implementation order, fresh review, decisions and shortcut log.
