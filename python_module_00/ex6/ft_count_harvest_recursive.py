def ft_count_harvest_recursive() -> None:
    def aux(qtd) -> None:
        if (qtd > 1):
            aux(qtd - 1)
        print(f"Day {qtd}")
    qtd2 = int(input("Days until harvest: "))
    aux(qtd2)
    print("Harvest time!")
