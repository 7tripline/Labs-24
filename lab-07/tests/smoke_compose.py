"""Integration check against a running Compose stack."""
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen, HTTPRedirectHandler, build_opener
from urllib.error import HTTPError

BASE = 'http://127.0.0.1:8000'
STATE = Path('/tmp/lab07-link-code')

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def get(path):
    with urlopen(BASE + path, timeout=10) as response:
        return json.load(response)

assert get('/health') == {'status': 'ok'}
if '--persisted' in sys.argv:
    code = STATE.read_text().strip()
    assert get('/links/' + code)['clicks'] == 2
    print('Redis persistence: OK')
else:
    url = 'https://example.com/a'
    request = Request(BASE + '/links', data=json.dumps({'url': url}).encode(),
                      headers={'Content-Type': 'application/json'}, method='POST')
    with urlopen(request, timeout=10) as response:
        assert response.status == 201
        code = json.load(response)['code']
    assert get('/links/' + code)['clicks'] == 0
    for _ in range(2):
        try:
            build_opener(NoRedirect()).open(BASE + '/r/' + code, timeout=10)
        except HTTPError as exc:
            assert exc.code == 302 and exc.headers['Location'] == url
        else:
            raise AssertionError('Expected HTTP 302')
    assert get('/links/' + code)['clicks'] == 2
    STATE.write_text(code)
    print('Create, redirect, counter: OK')
