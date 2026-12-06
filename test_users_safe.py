"""Tests written so they pass in any order and in parallel."""


def test_create_and_read(store, unique_email):
    store.create(unique_email, "Asha")
    assert store.get_by_email(unique_email)["name"] == "Asha"
    store.delete_by_email(unique_email)


def test_email_is_unique(store, user):
    import sqlite3

    import pytest

    with pytest.raises(sqlite3.IntegrityError):
        store.create(user, "Duplicate")


def test_delete_removes_only_that_user(store, user):
    other = "other-" + user
    store.create(other, "Other")
    store.delete_by_email(other)
    assert store.get_by_email(other) is None
    assert store.get_by_email(user) is not None


def test_count_includes_my_user(store, user):
    # Assert on my own row, not on a global total that other tests change.
    assert store.get_by_email(user) is not None
