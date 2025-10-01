import numpy as np

boolean = np.bool_(True)
print(boolean)
print(type(boolean))

string = np.str_('este é um texto')
print(string)
print(type(string))

#inteiro de 32 bits
inteiro = np.intc(-102)
#inteiro de 32 bits sem sinal
uinteiro = np.uintc(102)
#inteiro de 64 bits
long = np.int_(84848484)
#inteiro de 64 bits sem sinal
ulong = np.uint(34353434)

print(inteiro, type(inteiro))
print(uinteiro, type(uinteiro))
print(long, type(long))
print(ulong, type(ulong))