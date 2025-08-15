from openff.toolkit.typing.engines.smirnoff import ForceField
import click

@click.command()
@click.argument("initial_ff")
def clean(initial_ff):
    """
    Load a force field from INITIAL_FF, remove cosmetic attributes,
    and overwrite the original file.

    Usage: 
        python clean.py openff-0.2.0.offxml
    
    """
    ff = ForceField(initial_ff, allow_cosmetic_attributes=True)
    ff.to_file(initial_ff, discard_cosmetic_attributes=True)

    click.echo(f"Cleaned force field saved (overwritten) at {initial_ff}")

if __name__ == "__main__":
    clean()
