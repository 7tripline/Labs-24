import pytest
from main import Logger

def test_info_threshold():
    log = Logger('INFO')
    assert not log.log('DEBUG', 'hidden')
    assert log.log('INFO', 'start')
    assert log.log('ERROR', 'failed')
    assert log.messages == ['[INFO] start', '[ERROR] failed']

def test_debug_threshold():
    log = Logger('DEBUG')
    assert all(log.log(level, 'test') for level in ('DEBUG','INFO','ERROR'))
    assert len(log.messages) == 3

def test_error_threshold():
    log = Logger('ERROR')
    assert not log.log('INFO', 'skip')
    assert log.log('ERROR', 'keep')

def test_invalid_levels():
    with pytest.raises(ValueError):
        Logger('WARN')
    with pytest.raises(ValueError):
        Logger().log('WARN', 'x')

def test_export(tmp_path):
    log = Logger()
    log.log('INFO', 'Привет')
    path = tmp_path / 'logs' / 'example.log'
    log.export(path)
    assert path.read_text(encoding='utf-8') == '[INFO] Привет\n'
