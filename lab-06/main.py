from pathlib import Path

LEVELS = {'DEBUG': 10, 'INFO': 20, 'ERROR': 40}

class Logger:
    def __init__(self, minimum='INFO'):
        if minimum not in LEVELS:
            raise ValueError('Unknown minimum level')
        self.minimum = minimum
        self.messages = []

    def log(self, level, message):
        if level not in LEVELS:
            raise ValueError('Unknown level')
        if LEVELS[level] < LEVELS[self.minimum]:
            return False
        self.messages.append(f'[{level}] {message}')
        return True

    def export(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(''.join(line + '\n' for line in self.messages), encoding='utf-8')

if __name__ == '__main__':
    logger = Logger('INFO')
    logger.log('DEBUG', 'Internal details')
    logger.log('INFO', 'Application started')
    logger.log('ERROR', 'Example error')
    logger.export('logs/example.log')
