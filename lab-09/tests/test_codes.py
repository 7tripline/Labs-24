import random
import pytest
from main import ALPHABET, CodeRegistry

def test_unique_batch():
    registry = CodeRegistry(chooser=random.Random(24).choice)
    codes = [registry.generate() for _ in range(1000)]
    assert len(set(codes)) == 1000
    assert all(len(code) == 6 and set(code) <= set(ALPHABET) for code in codes)
    assert registry.used == set(codes)

def test_retry_after_collision():
    values = iter('aab')
    registry = CodeRegistry(length=1, chooser=lambda _: next(values))
    assert registry.generate() == 'a'
    assert registry.generate() == 'b'

def test_retry_limit():
    registry = CodeRegistry(length=1, max_attempts=2, chooser=lambda _: 'a')
    registry.generate()
    with pytest.raises(RuntimeError, match='retry limit'):
        registry.generate()

def test_exhaustion():
    registry = CodeRegistry(length=1, chooser=lambda _: 'a')
    registry.used.update(ALPHABET)
    with pytest.raises(RuntimeError, match='exhausted'):
        registry.generate()

@pytest.mark.parametrize('length,attempts', [(0,1), (1,0), (-1,1)])
def test_invalid_parameters(length, attempts):
    with pytest.raises(ValueError):
        CodeRegistry(length, attempts)

def test_default_generator():
    assert set(CodeRegistry().generate()) <= set(ALPHABET)
