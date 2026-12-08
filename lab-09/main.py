import random
import secrets
import string

ALPHABET = string.ascii_letters + string.digits

class CodeRegistry:
    def __init__(self, length=6, max_attempts=100, chooser=None):
        if length < 1 or max_attempts < 1:
            raise ValueError('Positive length and max_attempts required')
        self.length = length
        self.max_attempts = max_attempts
        self.chooser = secrets.choice if chooser is None else chooser
        self.used = set()

    def generate(self):
        if len(self.used) >= len(ALPHABET) ** self.length:
            raise RuntimeError('Code space exhausted')
        for _ in range(self.max_attempts):
            code = ''.join(self.chooser(ALPHABET) for _ in range(self.length))
            if code not in self.used:
                self.used.add(code)
                return code
        raise RuntimeError('Collision retry limit reached')

if __name__ == '__main__':
    # Deterministic random is suitable for a repeatable teaching demo only.
    demo = CodeRegistry(chooser=random.Random(24).choice)
    for _ in range(5):
        print(demo.generate())
