import re

def slugify(title: str) -> str:
    value = re.sub(r'\s+', '-', title.lower())
    value = re.sub(r'[^a-z0-9-]', '', value)
    return re.sub(r'-+', '-', value).strip('-')

def unique_slug(title: str, existing: set[str]) -> str:
    base = slugify(title)
    if base not in existing:
        return base
    number = 2
    while f'{base}-{number}' in existing:
        number += 1
    return f'{base}-{number}'
