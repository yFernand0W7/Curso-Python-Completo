# Input

entrada_usuario = int(input('Digite 1 para verdadeiro e 0 para falso: '))
valor_inteiro = int(entrada_usuario)
valor_logico = bool(entrada_usuario)
if valor_logico == 1:
    valor_logico = 'verdadeiro'
else:
    valor_logico = 'falso'
print(f'Você escolheu o valor {valor_inteiro} que é {valor_logico}')