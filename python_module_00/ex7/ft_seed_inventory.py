def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    formated = seed_type[0].upper() + seed_type[1:]
    if (unit == "packets"):
        unit = "packets available"
    elif (unit == "grams"):
        unit = "grams total"
    elif (unit == "area"):
        print(f"{formated} seeds: covers {quantity} square meters")
        return
    else:
        print("Unknown unit type")
        return
    print(f"{formated} seeds: {quantity} {unit}")
