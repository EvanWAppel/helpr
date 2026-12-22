import pytest

from helpr_api.app import create_app


def test_debug_logs_show_when_log_level_is_debug(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setenv("LOG_LEVEL", "debug")

    create_app()

    assert "app created" in caplog.messages


def test_debug_logs_hidden_at_default_level(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.delenv("LOG_LEVEL", raising=False)

    create_app()

    assert "app created" not in caplog.messages


def test_unknown_log_level_fails_loudly(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOG_LEVEL", "chatty")

    with pytest.raises(ValueError, match="CHATTY"):
        create_app()
