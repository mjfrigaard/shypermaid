import pytest


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Mark every test that starts a Playwright browser as e2e.

    `page` and any fixture built on it depend on `browser`, so checking the
    full fixture closure for `browser` catches them all.
    """
    for item in items:
        if "browser" in getattr(item, "fixturenames", ()):
            item.add_marker(pytest.mark.e2e)
