# Assertion ownership

This step removes no tests or assertions. All 381 discovery IDs in the [baseline inventory](baseline.md) remain in the `controls` job. `check` remains a separate required job. R2 requires proof before any future consolidation; the following are candidates examined, not approved removals.

| Existing test ID and assertion | Invariant and fixture boundary | Retained owner and consuming gate | Evidence |
| --- | --- | --- | --- |
| `test_plans.ValidPlanTests.test_valid_plan_passes`: CLI returns pass and no findings | R2: valid plan fixture through in-process CLI and selected checks | Same ID; `controls` | Full discovery; valid fixture |
| `test_plans.BadPlanTests.test_each_bad_plan_fails_with_its_rule`: error, path and severity for seven cases | R2: missing gate, missing evidence, ID mismatch, unknown dependency, cycle, touch overlap and shared lane at CLI boundary | Same ID; `controls` | Focused negative run passed all subtests |
| `test_consumer.ConsumerTests.test_good_consumer_passes` and `test_bad_consumer_fails_with_missing_gate`: installed CLI exit and status or rule | R2: good and bad consumer trees through an installed package and isolated process | Same IDs; `controls` | Full discovery; focused negative consumer case passed |
| `test_plans.CompatibilityTests.test_library_agrees_with_template_script_on_fixtures` and `test_library_agrees_with_template_script_on_this_repository`: pass/fail agreement | R2: library and separate template script parity; valid and invalid fixture cases and repository | Same IDs; `controls`; script also contributes to standalone `check` | Full discovery; do not substitute for CLI result assertions |

Schema and graph load common step metadata, but are separate checks with different findings and statuses. `plans.schema` validates fields, required plan files and evidence. `plans.graph` reports dependencies, cycles, touch overlap and shared lanes. The missing-gate and unknown-dependency cases above exercise different outcomes. Installed consumer exit and JSON behavior is not equivalent to the fixture's in-process check. No mutation of an assertion is required to justify a removal because none was removed. The existing bad fixtures are fixed negative controls and assert their intended rule, path and severity.

For all other test IDs, ownership remains with the unchanged ID in [baseline](baseline.md). No test was renamed, skipped, replaced or consolidated. `check` continues to run its own context, preflight and secret guards, including the pull-request range guard; it does not depend on the `controls` suite.
