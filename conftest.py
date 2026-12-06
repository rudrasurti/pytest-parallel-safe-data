import uuid

import pytest

from user_store import UserStore


def pytest_addoption(parser):
    parser.addoption("--shared-db", action="store_true", help="make all xdist workers use one database file")
    parser.addoption("--run-fragile", action="store_true", help="run the deliberately fragile examples")


def pytest_configure(config):
    config.addinivalue_line("markers", "fragile: deliberately fragile example, skipped by default")


def pytest_collection_modifyitems(config, items):
    if config.getoption("--run-fragile"):
        return
    skip = pytest.mark.skip(reason="fragile example; use --run-fragile")
    for item in items:
        if "fragile" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def db_path(request, tmp_path_factory):
    if request.config.getoption("--shared-db"):
        # All workers share one file: this is what exposes tests that are not parallel-safe.
        base = tmp_path_factory.getbasetemp()
        root = base.parent if base.name.startswith("popen-gw") else base
        return str(root / "shared-users.db")
    # Default: one database file per pytest-xdist worker.
    return str(tmp_path_factory.mktemp("db") / "users.db")


@pytest.fixture
def store(db_path):
    return UserStore(db_path)


@pytest.fixture
def unique_email():
    # A fresh identifier for every test: no test depends on another test's data.
    return f"user-{uuid.uuid4().hex[:12]}@example.test"


@pytest.fixture
def user(store, unique_email):
    store.create(unique_email, "Test User")
    yield unique_email
    # Teardown runs even if the test body failed.
    store.delete_by_email(unique_email)
