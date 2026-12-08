from main import slugify, unique_slug

def test_lowercase():
    assert slugify('My Project 42') == 'my-project-42'

def test_hyphens():
    assert slugify('  A -- B  ') == 'a-b'

def test_cyrillic():
    assert slugify('Привет!') == ''

def test_punctuation():
    assert slugify('API! v2.0') == 'api-v20'

def test_whitespace():
    assert slugify('A\tB\nC') == 'a-b-c'

def test_available():
    assert unique_slug('Demo', {'other'}) == 'demo'

def test_collision():
    existing = {'demo', 'demo-2', 'demo-4'}
    assert unique_slug('Demo', existing) == 'demo-3'
    assert existing == {'demo', 'demo-2', 'demo-4'}

def test_empty_collision():
    assert unique_slug('!!!', {''}) == '-2'
