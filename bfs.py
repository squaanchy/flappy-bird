


def bfs(tab, val):
    born_min = 0
    born_max = len(tab) - 1

    while born_min <= born_max:
        indice_millieu = (born_max + born_min)//2
        if tab[indice_millieu] == val:
            return indice_millieu
        elif val < tab[indice_millieu]:
            born_max = indice_millieu - 1
        else:
            born_min = indice_millieu + 1

    return -1


tab = [3, 4, 5, 8, 10, 20, 30]
bfs(tab, 3)