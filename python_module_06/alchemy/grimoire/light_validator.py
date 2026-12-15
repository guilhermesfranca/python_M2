from . import light_spellbook


def validate_ingredients(ingredients: str) -> str:
    splitt = ingredients.lower().split(" ")
    ls = light_spellbook.light_spell_allowed_ingredients()
    for i in splitt:
        if i in ls:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
