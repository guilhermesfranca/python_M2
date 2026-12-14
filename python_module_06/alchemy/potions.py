from .elements import create_air, create_earth


def healing_potion() -> str:
    return (
        f"Healing potion brewed with {create_earth}"
        f"and {create_air}")
