import os
import secrets
from urllib.parse import urlsplit
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

app = FastAPI(title='Short links')

class LinkInput(BaseModel):
    url: str

def store(request):
    if not hasattr(request.app.state, 'redis'):
        from redis import Redis
        request.app.state.redis = Redis.from_url(os.getenv('REDIS_URL', 'redis://localhost:6379/0'), decode_responses=True)
    return request.app.state.redis

@app.get('/health')
def health(request: Request):
    try:
        if store(request).ping():
            return {'status': 'ok'}
    except Exception as exc:
        raise HTTPException(503, 'Storage unavailable') from exc
    raise HTTPException(503, 'Storage unavailable')

@app.post('/links', status_code=201)
def create(data: LinkInput, request: Request):
    try:
        url = urlsplit(data.url)
        valid = url.scheme in ('http', 'https') and bool(url.hostname) and not any(c.isspace() for c in data.url)
    except ValueError:
        valid = False
    if not valid:
        raise HTTPException(400, 'Expected HTTP(S) URL')
    db = store(request)
    for _ in range(20):
        code = secrets.token_hex(4)
        # Atomic reservation: do not overwrite existing codes.
        if db.set('link:' + code, data.url, nx=True):
            base = os.getenv('BASE_URL', 'http://localhost:8000').rstrip('/')
            return {'code': code, 'url': data.url, 'short_url': f'{base}/r/{code}'}
    raise HTTPException(503, 'Could not allocate code')

@app.get('/links/{code}')
def info(code: str, request: Request):
    db = store(request)
    url = db.get('link:' + code)
    if url is None:
        raise HTTPException(404, 'Unknown link')
    return {'code': code, 'url': url, 'clicks': int(db.get('clicks:' + code) or 0)}

@app.get('/r/{code}', status_code=302, response_class=RedirectResponse)
def redirect(code: str, request: Request):
    db = store(request)
    url = db.get('link:' + code)
    if url is None:
        raise HTTPException(404, 'Unknown link')
    db.incr('clicks:' + code)
    return RedirectResponse(url, status_code=302)
