import pytest

KEY_FILE_ENV = "ELECTRICITY_MAPS_API_KEY_FILE"


@pytest.fixture(autouse=True)
def _no_ambient_key_file(monkeypatch):
    # A key file exported in the developer's shell would otherwise replace the
    # config key every test sets.
    monkeypatch.delenv(KEY_FILE_ENV, raising=False)
