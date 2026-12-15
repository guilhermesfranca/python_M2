from . import light_validator


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    valid = light_validator.validate_ingredients(ingredients)
    return f"Spell recorded: {spell_name} ({valid})"


if __name__ == "__main__":
    print(light_spell_record("Fantasy", "Earth, wind and fire"))
