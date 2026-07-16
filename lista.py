import math

N = int(input())
lista = list(map(int, input().split()))
tamanho = len(lista)
pos = 0
resultado = 0

while pos <= math.floor(tamanho/2):
    if lista[pos] == lista[tamanho-pos-1]:
        pos += 1
        continue

    if lista[pos] > lista[tamanho-pos-1]:
        soma = lista[tamanho-pos-1] + lista[tamanho-pos-2]
        lista[tamanho-pos-2] = soma
        del lista[tamanho-pos-1]
    else:
        soma = lista[0] + lista[1]
        lista[1] = soma
        del lista[0]
    
    resultado += 1
    tamanho = len(lista)

print(resultado)