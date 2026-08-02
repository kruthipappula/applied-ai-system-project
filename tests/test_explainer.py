import json
import types

import pytest

from src import explainer


class _FakeResponse:
    def __init__(self, text):
        self.content = [types.SimpleNamespace(text=text)]


class _FakeMessages:
    def __init__(self, response=None, exc=None):
        self._response = response
        self._exc = exc

    def create(self, **kwargs):
        if self._exc is not None:
            raise self._exc
        return self._response


class _FakeClient:
    def __init__(self, response=None, exc=None):
        self.messages = _FakeMessages(response, exc)


class _FakeAnthropicModule:
    def __init__(self, response=None, exc=None):
        self._response = response
        self._exc = exc

    def Anthropic(self):
        return _FakeClient(self._response, self._exc)


SAMPLE_RECS = [
    ({"id": 1, "title": "Song A", "artist": "Artist1"}, 2.5, "genre match"),
]
SAMPLE_SESSION_SONGS = [
    {"id": 1, "title": "Song A", "artist": "Artist1", "genre": "pop", "mood": "happy"},
]


def test_is_available_false_without_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule())
    assert explainer.is_available() is False


def test_is_available_false_without_sdk(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(explainer, "anthropic", None)
    assert explainer.is_available() is False


def test_explain_recommendations_falls_back_when_unavailable(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule())

    result = explainer.explain_recommendations({}, SAMPLE_RECS)

    assert result == {}


def test_explain_recommendations_falls_back_on_api_exception(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(exc=RuntimeError("boom")))

    result = explainer.explain_recommendations({}, SAMPLE_RECS)

    assert result == {}


def test_explain_recommendations_falls_back_on_malformed_json(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(response=_FakeResponse("not json")))

    result = explainer.explain_recommendations({}, SAMPLE_RECS)

    assert result == {}


def test_explain_recommendations_parses_valid_response(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    payload = json.dumps([{"id": 1, "explanation": "great genre match"}])
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(response=_FakeResponse(payload)))

    result = explainer.explain_recommendations({}, SAMPLE_RECS)

    assert result == {1: "great genre match"}


def test_explain_recommendations_ignores_unknown_ids(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    payload = json.dumps([{"id": 999, "explanation": "not a real song"}])
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(response=_FakeResponse(payload)))

    result = explainer.explain_recommendations({}, SAMPLE_RECS)

    assert result == {}


def test_summarize_session_returns_empty_when_unavailable(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule())

    assert explainer.summarize_session({}, SAMPLE_SESSION_SONGS) == ""


def test_summarize_session_returns_empty_on_no_songs(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(response=_FakeResponse("summary text")))

    assert explainer.summarize_session({}, []) == ""


def test_summarize_session_falls_back_on_exception(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(explainer, "anthropic", _FakeAnthropicModule(exc=RuntimeError("boom")))

    assert explainer.summarize_session({}, SAMPLE_SESSION_SONGS) == ""


def test_summarize_session_returns_text_on_success(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(
        explainer, "anthropic", _FakeAnthropicModule(response=_FakeResponse("  A happy pop-leaning session.  "))
    )

    result = explainer.summarize_session({}, SAMPLE_SESSION_SONGS)

    assert result == "A happy pop-leaning session."
