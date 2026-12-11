"""Transport tests use fixtures; they are not genuine Purdue interactions."""
import io
from urllib.error import HTTPError, URLError
import pytest
from src import ai_analyst


def test_missing_key_fails_without_network(monkeypatch):
    monkeypatch.delenv('GENAI_API_KEY', raising=False)
    with pytest.raises(ValueError, match='GENAI_API_KEY'):
        ai_analyst.list_models()


def test_authentication_failure_does_not_expose_key(monkeypatch):
    monkeypatch.setenv('GENAI_API_KEY', 'fixture-private-value')
    def reject(*args, **kwargs):
        raise HTTPError('https://example.invalid', 401, 'Unauthorized', {}, None)
    monkeypatch.setattr(ai_analyst, 'urlopen', reject)
    with pytest.raises(ValueError, match='HTTP 401') as exc:
        ai_analyst.list_models()
    assert 'fixture-private-value' not in str(exc.value)


def test_network_failure_is_graceful(monkeypatch):
    monkeypatch.setenv('GENAI_API_KEY', 'fixture')
    def fail(*args, **kwargs):
        raise URLError('fixture')
    monkeypatch.setattr(ai_analyst, 'urlopen', fail)
    with pytest.raises(ValueError, match='unavailable'):
        ai_analyst.list_models()


def test_rate_limit_null_retries_once_and_fails(monkeypatch):
    monkeypatch.setenv('GENAI_API_KEY', 'fixture')
    calls=[]
    class Response(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *args): self.close()
    def null_response(*args, **kwargs):
        calls.append(1)
        return Response(b'null')
    monkeypatch.setattr(ai_analyst, 'urlopen', null_response)
    monkeypatch.setattr(ai_analyst.time, 'sleep', lambda seconds: None)
    with pytest.raises(ValueError, match='null'):
        ai_analyst.list_models()
    assert len(calls) == 2


def test_malformed_completion_rejected(monkeypatch):
    monkeypatch.setattr(ai_analyst, 'list_models', lambda: ['fixture-model'])
    monkeypatch.setattr(ai_analyst, '_request', lambda *args: {'choices': []})
    with pytest.raises(ValueError, match='Malformed'):
        ai_analyst.challenge('fixture-model', 'fixture prompt')
