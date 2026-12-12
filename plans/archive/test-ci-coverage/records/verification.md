# Local verification

## Scope and limits

The paired snapshots are baseline `9655c392cd9465eb4029447f1371f32ad8ed52f8` and candidate `83b2dd93428a5840bcac222cba2658bc49bce676`. Both are clean, detached, Git-rooted copies. The later review closure at `a86decd8bb919fe863fdbc74411bdc647cd02f5d` and this verification record are not included in the paired candidate. The review record identifies the reviewed snapshot. Current hosted evidence for the final candidate is pending; these local results do not replace it.

The snapshot diff changes only guidance, review skills, plan records and plan step status. It does not change product code, tests, configuration, workflows or required job definitions. All baseline tests and assertions retain their existing owners; see [assertions](assertions.md). The baseline lists all 381 test IDs. The runner reports successful parent test IDs, but does not expand successful subtest cases. Coverage instrumentation was not run. Existing fixed bad-plan and installed-consumer negative tests passed in step 02; no new independent assertion-removal mutation was run because no assertion was removed. These facts limit the evidence; they do not establish expanded subtest or mutation parity by measurement.

## Paired offline runs

Both snapshots ran on the same Linux WSL2 host and Python 3.12.3. Each of three pairs ran baseline first, then candidate, with `PYTHONPATH=src` and `PYTHONDONTWRITEBYTECODE=1`. Each run used these commands from its repository root:

```sh
python3 -m unittest discover -s tests -v
python3 -m deterministic_controls check --root . --profile ci --format json --report <scratch-report>
python3 scripts/check_context.py
python3 scripts/plan_preflight.py --all
python3 scripts/secret_guard.py --tracked
```

All six runs passed. Each ran 381 tests, with no reported skips. Each JSON report passed all seven CI controls: `context.index-freshness`, `markdown.local-links`, `plans.graph`, `plans.schema`, `repo.forbidden-artifacts`, `security.personal-data` and `security.secrets`. Logs and reports are retained in external scratch. The pull-request-only range guard needs the actual event base and head. Release build and hosted jobs were not run as part of these pairs.

| Snapshot | Pair 1 | Pair 2 | Pair 3 | Median | Range |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 21.79 s | 25.57 s | 28.82 s | 25.57 s | 7.03 s |
| Candidate | 21.63 s | 27.46 s | 24.06 s | 24.06 s | 5.83 s |

The median difference is smaller than the observed run-to-run spread. It does not show a reliable speedup. These local timings do not predict hosted runner times. See [reuse](reuse.md) for the measured no-change decisions.

## Pipeline and pending evidence

The snapshot diff leaves both required `check` and `controls` workflows unchanged. Their triggers, action pins, permissions, report upload and conditional pull-request secret range guard remain as described in [baseline](baseline.md). No tag, schedule, deployment or release workflow exists in the two workflow files; the manual release script remains a separate local prerequisite. The baseline's historic hosted success is not proof for this candidate. Before plan closure, verify the latest hosted attempts against the exact final head, base, repository, checkout revision and both required job names. Treat missing, stale, skipped, neutral or failed evidence separately.

## Hosted implementation candidate

[PR #11](https://github.com/dullroar/deterministic-controls/pull/11) had base `9655c392cd9465eb4029447f1371f32ad8ed52f8`, implementation head `a86decd8bb919fe863fdbc74411bdc647cd02f5d` and synthetic candidate `104592f899746382951f051ab165ab3f93c7f530`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/context.yml` attempt 1 completed with `check` (success). [Actions run](https://github.com/dullroar/deterministic-controls/actions/runs/49015442781)
- `.github/workflows/controls.yml` attempt 1 completed with `controls` (success). [Actions run](https://github.com/dullroar/deterministic-controls/actions/runs/49015442698)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.

The preliminary controls workflow uploaded its existing nonempty `controls-report` artifact. The same artifact is expected on the final candidate.
