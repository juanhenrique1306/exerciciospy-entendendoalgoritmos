# pesquisa binária consiste em pegar o total de uma lista e ir dividindo para verificar se o número está acima ou abaixo da divisão
# este método necessita que a lista esteja ordenada
# ex: estou em busca do número 30 num range de 1...100 (pego 100 e divido por dois), logo após isso é verificado se o número 30 está abaixo de 50
# ou acima de 50, assim acontece sucessivamente até encontrar o número (50 / 2 = 25), pronto, o número 30 está acima de 25.

#pegar o tamanho do array e ir fazendo a divisao por dois ate chegar no valor, verifico se esta acima ou abaixo da divisao, se estiver acima descarta vice-versa

array_numeros = list(range(1, 101))
findy = 11

inicio = 0
fim = len(array_numeros) - 1
meio = 0

while inicio <= fim:
    meio = (inicio + fim) // 2

    # Comparamos o valor do MEIO
    valor_meio = array_numeros[meio]

    if valor_meio == findy:
        print(f"Encontrado: {valor_meio} no índice {meio}")
        break

    # Se o valor do meio é MENOR que o alvo (ex: 50 < 30? Não)
    # Se fosse menor, teríamos que buscar na direita (aumentar o inicio)
    elif valor_meio < findy:
        inicio = meio + 1

    # Se o valor do meio é MAIOR que o alvo (ex: 50 > 30? Sim)
    # Temos que buscar na esquerda (diminuir o fim)
    elif valor_meio > findy:
        fim = meio - 1

else:
    # O 'else' do while roda se o loop terminar sem o 'break'
    print("Não encontrado")









