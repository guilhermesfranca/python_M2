from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    splitt = ingredients.lower().split(" ")
    ls = dark_spell_allowed_ingredients()
    for i in splitt:
        if i in ls:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
