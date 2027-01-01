import asyncio
import pytest
from fastapi import HTTPException


def test_webhook(monkeypatch):
    for key, value in {
        "BOT_TOKEN": "1234:test", "WEBHOOK_SECRET": "test-secret",
        "WEBHOOK_URL": "https://example.org/", "DATABASE_URL": "sqlite://",
        "REDIS_URL": "redis://localhost",
    }.items():
        monkeypatch.setenv(key, value)
    from app import main
    from unittest.mock import AsyncMock
    from unittest.mock import Mock
    from types import SimpleNamespace
    from app.bot import handlers
    user = SimpleNamespace(id=7, timezone="Asia/Tokyo", dnd_start="22:00", dnd_end="08:00")
    monkeypatch.setattr(handlers, "get_or_create_user", Mock(return_value=user))
    lookup = Mock(return_value=None)
    monkeypatch.setattr(handlers, "find_task_by_id", lookup)
    callback = SimpleNamespace(from_user=SimpleNamespace(id=8000), message=AsyncMock(),
                               data="done:45", answer=AsyncMock())
    asyncio.run(handlers.cb_done(callback, None))
    lookup.assert_called_once_with(None, 7, 45)
    register = AsyncMock()
    monkeypatch.setattr(main.bot, "set_webhook", register)
    asyncio.run(main.startup())
    register.assert_awaited_once_with("https://example.org/webhook", secret_token="test-secret")
    for header in (None, "wrong"):
        with pytest.raises(HTTPException) as error:
            asyncio.run(main.telegram_webhook(None, header))
        assert error.value.status_code == 403
