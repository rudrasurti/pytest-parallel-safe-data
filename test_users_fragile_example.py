"""Deliberately fragile example, skipped by default.

test_b reads a row that test_a creates. It passes only when test_a ran first on the
same database. Run test_b alone, or with xdist on separate databases, and it fails:

    pytest --run-fragile tests/test_users_fragile_example.py::test_b_reads_what_a_created
"""
import pytest

pytestmark = pytest.mark.fragile

SHARED_EMAIL = "created-by-test-a@example.test"


def test_a_creates_user(store):
    if store.get_by_email(SHARED_EMAIL) is None:
        store.create(SHARED_EMAIL, "Created by A")


def test_b_reads_what_a_created(store):
    assert store.get_by_email(SHARED_EMAIL) is not None  # hidden dependency on test_a
