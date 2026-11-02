import pytest


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path, monkeypatch):
    """Every test gets its own settings file, never the user's registry."""
    monkeypatch.setenv("VJSON_STUDIO_SETTINGS", str(tmp_path / "settings.ini"))
