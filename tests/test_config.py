"""Configuration tests."""

import pytest
from pydantic import ValidationError

from chatbot.core.config import Settings, get_settings


def test_settings_load_from_env(test_settings) -> None:
    assert test_settings.app_name == "chat-bot-test"
    assert test_settings.environment == "development"
    assert test_settings.log_level == "WARNING"
    assert test_settings.debug is False


def test_invalid_environment_raises_validation_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "invalid")
    get_settings.cache_clear()

    with pytest.raises(ValidationError):
        Settings()
