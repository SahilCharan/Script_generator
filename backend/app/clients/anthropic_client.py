"""Anthropic client wrapper. Single place to pin the model + caching config."""
import os
from anthropic import AsyncAnthropic

_client: AsyncAnthropic | None = None

MODEL_OPUS = "claude-opus-4-5"
MODEL_HAIKU = "claude-haiku-4-5"


def has_anthropic_key() -> bool:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    return bool(api_key) and "..." not in api_key and api_key != "sk-ant-"


def client() -> AsyncAnthropic:
    global _client
    if _client is None:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not has_anthropic_key():
            raise RuntimeError("ANTHROPIC_API_KEY not set")
        _client = AsyncAnthropic(api_key=api_key)
    return _client
