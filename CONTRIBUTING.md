# Contributing

## Commands

```bash
python -m pip install -r requirements-dev.txt
python link_budget.py
python -m pytest -q
ruff check .
```

## Evidence rules

1. Every curve/metric must be produced by the script; do not hand-edit `results/`.
2. Label analytical/synthetic results as such; never present them as measured data.
3. Do not claim hardware, full-wave or thesis validation.
4. Do not backdate commits or buy stars/commits.
5. Do not commit personal data, local absolute paths, credentials or unauthorized third-party data.

## Privacy scan

```bash
grep -rInE 'C:\Users\|/home/|@|api[_-]?key|secret|password|Bearer ' .   --exclude-dir=.git --exclude-dir=.venv
git status --ignored
git ls-files
```
