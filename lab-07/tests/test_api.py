import pytest
from fastapi.testclient import TestClient
from app.main import app

class MemoryRedis:
    def __init__(self):
        self.data = {}
    def ping(self):
        return True
    def set(self, key, value, nx=False):
        if nx and key in self.data:
            return None
        self.data[key] = value
        return True
    def get(self, key):
        return self.data.get(key)
    def incr(self, key):
        self.data[key] = int(self.data.get(key, 0)) + 1
        return self.data[key]

@pytest.fixture
def client():
    app.state.redis = MemoryRedis()
    yield TestClient(app)
    del app.state.redis

def test_create_redirect_and_statistics(client):
    response = client.post('/links', json={'url':'https://example.com/a'})
    assert response.status_code == 201
    code = response.json()['code']
    assert client.get(f'/links/{code}').json()['clicks'] == 0
    for _ in range(2):
        result = client.get(f'/r/{code}', follow_redirects=False)
        assert result.status_code == 302
        assert result.headers['location'] == 'https://example.com/a'
    assert client.get(f'/links/{code}').json()['clicks'] == 2

def test_invalid_and_missing(client):
    assert client.post('/links', json={'url':'ftp://example.com'}).status_code == 400
    assert client.get('/r/missing').status_code == 404
    assert client.get('/links/missing').status_code == 404
    assert client.get('/health').json() == {'status':'ok'}

def test_collision(client, monkeypatch):
    values = iter(['first', 'first', 'second'])
    monkeypatch.setattr('app.main.secrets.token_hex', lambda _: next(values))
    first = client.post('/links', json={'url':'https://example.com/a'}).json()
    second = client.post('/links', json={'url':'https://example.com/b'}).json()
    assert first['code'] == 'first' and second['code'] == 'second'
    assert client.get('/links/first').json()['url'] == 'https://example.com/a'
