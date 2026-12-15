# Audit record

base-commit: 93e2122b9a80308592e6b3c7e9c645b27d5d573a
python-version: 3.12.3
suite-command: PYTHONPATH=src python3 -c "import io,sys,unittest; s=io.StringIO(); r=unittest.TextTestRunner(stream=s,verbosity=2).run(unittest.defaultTestLoader.discover('tests', pattern='test*.py')); sys.stdout.write(s.getvalue()); sys.exit(not r.wasSuccessful())"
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
run-1-ids: 381
run-1-id-hash: 0f5ca0c25838b700
run-2-seconds: 19.9
run-2-exit: 0
run-2-ids: 381
run-2-id-hash: 0f5ca0c25838b700
run-3-seconds: 19.3
run-3-exit: 0
run-3-ids: 381
run-3-id-hash: 0f5ca0c25838b700
report-split: no
median-seconds: 19.4
ids-equal: yes
result: pass
