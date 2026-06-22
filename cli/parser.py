import click
from core.calculator import calculate

@click.command()
@click.argument('expression_parts', nargs = -1)
def calc(expression_parts):
    """CLI калькулятор"""
    raw_expression = "".join(expression_parts)

    if not raw_expression:
        raise click.UsageError("Введите выражение")

    try:
        result = calculate(raw_expression)
        click.echo(result)
    except ValueError as e:
        raise click.ClickException(str(e))