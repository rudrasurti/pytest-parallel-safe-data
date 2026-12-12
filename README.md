[![tests](https://github.com/rudrasurti/pytest-parallel-safe-data/actions/workflows/tests.yml/badge.svg)](https://github.com/rudrasurti/pytest-parallel-safe-data/actions/workflows/tests.yml)

# pytest-parallel-safe-data

A small demo of one idea: tests that run in parallel should not share data. Each test here creates
its own uniquely named data and cleans it up, so the suite passes in any order and under
`pytest-xdist`.

This is a teaching example built around a SQLite user store. It is not taken from any employer project.

## Run it

```bash
pip install -r requirements.txt
pytest                       # serial
pytest -n 4                  # parallel, one database file per worker
pytest -n 4 --shared-db      # parallel, all workers on ONE database file
```

All three pass because every test uses a fresh identifier (`unique_email`) and asserts only on its own row.

## See a hidden dependency fail

`test_users_fragile_example.py` holds two tests where the second one silently depends on a
row created by the first. They are skipped by default.

```bash
pytest --run-fragile test_users_fragile_example.py                                   # passes (order happens to help)
pytest --run-fragile test_users_fragile_example.py::test_b_reads_what_a_created      # fails when run alone
```

## What to copy into your own suite

1. Generate a unique identifier per test (`uuid`), never a fixed email or username.
2. Assert on your own rows, not on global counts that other tests change.
3. Clean up in fixture teardown so a failing test does not leave data behind.
4. Run the suite in parallel and in random order in CI to find hidden dependencies early.

Docs: [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html), [pytest-xdist](https://pytest-xdist.readthedocs.io/).

## Layout

- `user_store.py`: the SQLite-backed store under test
- `conftest.py`: options and fixtures (`db_path`, `store`, `unique_email`, `user`)
- `test_users_safe.py`: parallel-safe tests
- `test_users_fragile_example.py`: the deliberate counter-example
