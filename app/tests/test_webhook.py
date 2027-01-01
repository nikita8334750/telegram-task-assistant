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
    register = AsyncMock()
    monkeypatch.setattr(main.bot, "set_webhook", register)
    asyncio.run(main.startup())
    register.assert_awaited_once_with("https://example.org/webhook", secret_token="test-secret")
    for header in (None, "wrong"):
        with pytest.raises(HTTPException) as error:
            asyncio.run(main.telegram_webhook(None, header))
        assert error.value.status_code == 403
