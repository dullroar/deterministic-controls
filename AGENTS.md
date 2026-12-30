# Agent contract

This repository is `deterministic-controls`. It is a versioned library of deterministic checks for repositories that follow the `repo-template` layout. The pre-commit hook runs the secret guard on staged files. See [Test and CI maintenance](#test-and-ci-maintenance) for the full gate.

## Standing rules

1. **No private data in tracked files.** Do not put PII, secrets, keys, tokens, passwords, personal paths or private host names in a file that Git tracks, because the repository can become public and its history keeps deleted text. This includes memory, plans, docs, logs and examples. Use placeholders. Keep working files outside the repository (see `~/repo-work` below).
2. **Start all work on a branch.** Do not commit to `main` directly, because a change reaches `main` only through a PR whose checks pass. This applies in a Git worktree too. A worktree does not replace a branch: create the branch first, or create the worktree with a new branch (`git worktree add -b <branch> <path>`).
3. **Write documents in Simplified Technical English** (ASD-STE100), or close to it. Use short sentences, one idea in each, active voice, simple words and consistent terms. The readers are technical and worldwide. Many do not read English as a first language. This rule applies to all Markdown and other English text.
4. **Do not push, publish or force-push** without authorization from the user, because other people can see a push and you cannot fully undo it. When the user says "PR it" or runs `/prit`, that is authorization to push the current branch, open a PR, merge it and delete the merged branch (see `docs/prit.md`). It does not cover other branches, force-push or a new remote.
5. User instructions come first. If sources conflict, use this order: user, this file, the named plan, `docs/`, `memory/`, code and tests, old notes.

<!-- BEGIN SHARED IMPLEMENTATION RULE -->
## Implementation rule

Before planning or changing code, confirm the need and trace the callers and data. Choose a solution in this order: existing repository code, standard library or platform features, installed dependencies, then a small complete implementation. Justify each new dependency, abstraction or option with a current requirement. Remove obsolete code when the contract permits it. Preserve security, accessibility, validation, error handling, correctness and effective tests.
<!-- END SHARED IMPLEMENTATION RULE -->

## Context

`memory/`, `plans/` and `scripts/` each have a generated `AGENTS.md` index. Its header holds the rules of that folder. `docs/` is for humans and has an index that you edit by hand: `docs/README.md`.

1. Read `memory/AGENTS.md`, `plans/AGENTS.md` and `scripts/AGENTS.md`.
2. Open only the files whose "Read me when" or "Run me when" line matches your task.
3. Stop when you know the decision, the files, the limits and how to verify.

A memory file starts with this front matter. The index is built from it.

```yaml
---
gist: "Read me when: <the situation in which an agent needs this file>"
---
```

### Plan rules

- A step file has front matter: `id`, `status`, `depends_on`, `touches`, `lane`, `gate`. A step is done only when its `evidence` is recorded.
- Give each step its own worktree and branch where steps can run in parallel.

### Generated indexes

Run `python3 scripts/build_indexes.py` after any change to a memory, a plan or a script.
CI uses `context.index-freshness` to reject stale indexes.
Run `python3 scripts/check_context.py` to check the `ci` profile locally.

## Validation

Run the smallest check that proves your change. For any change to Markdown, memory, plans or scripts, run `python3 scripts/check_context.py`.

## Test and CI maintenance

Load and validate shared metadata once per run or isolated worker when the inputs and failure semantics match. Keep mutable files, environments and fixture state local to each test. Before adding an assertion, find its current owner and check its input, boundary and effect. When retiring an assertion, map it to a retained assertion and update links from every covered requirement and gate. Keep negative cases, independent checks and their error behavior.

Run the full offline gate from the repository root with `PYTHONPATH=src`: `python3 -m unittest discover -s tests -v`, then `python3 -m deterministic_controls check --root . --profile ci --format json --report <scratch-report>`, `python3 scripts/check_context.py`, `python3 scripts/plan_preflight.py --all`, and `python3 scripts/secret_guard.py --tracked`. Use a scratch path outside the repository for the report. The pull-request workflow also runs `python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"`. Run `scripts/release_check.sh` before a release. Preserve both required CI jobs and their workflow conditions, pins, reports and security checks.

Record the exact commit and any staged, unstaged or untracked inputs for each run. A skip is not a pass: record its reason and determine whether the relevant gate requires that check. Missing, stale, failed or skipped required hosted evidence does not prove the candidate passed. Preserve the existing performance test bounds and measure the full gate when changing it.
