"""Feature A and Feature B: configuration security tests."""

from pydantic import SecretStr

from app.config import Settings


def test_settings_repr_hides_secret_values():
    # These are fake values made up for the test, so the S106 warning is expected here.
    settings = Settings(
        postgres_password=SecretStr("super-secret-value"),
        llm_api_key=SecretStr("another-secret"),
    )
    text = repr(settings)
    assert "super-secret-value" not in text
    assert "another-secret" not in text


def test_docs_enabled_only_in_development():
    assert Settings(app_environment="development").docs_enabled is True
    assert Settings(app_environment="production").docs_enabled is False


def test_required_settings_reject_missing_values():
    from unittest.mock import patch

    import pytest
    from pydantic import ValidationError

    with patch.dict("os.environ", {}, clear=True), pytest.raises(ValidationError):
        Settings(_env_file=None)
