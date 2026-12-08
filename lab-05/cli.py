import click
from rich.console import Console

@click.command()
@click.argument('name')
def hello(name):
    Console().print(f'Hello, {name}!', markup=False)

if __name__ == '__main__':
    hello()
