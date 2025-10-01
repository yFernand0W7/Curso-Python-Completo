import random

def get_random_lista(inicial, final, tam):
    """
    Retorna uma lista de números aleatórios.
    :param inicial: valor mínimo
    :param final: valor máximo
    :param tam: quantidade de números
    """
    lista = []
    for i in range(tam):
        num = random.randrange(inicial, final + 1)
        lista.append(num)
    return lista