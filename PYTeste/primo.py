def primo(numb):
    if numb > 1:
        for i in range(2, numb):
            if numb % i == 0:   # se achar um divisor, não é primo
                return False
        return True             # só chega aqui se não achou nenhum divisor
    else:
        return False