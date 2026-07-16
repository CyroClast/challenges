num_linhas = int(input())
atual = None
concorrentes = []

for _ in range(num_linhas):
    atual = int(input())
    if atual == 0:
        concorrentes.pop()
    else:
        concorrentes.append(atual)

soma = 0

for numero in concorrentes:
    soma += numero
    
print(soma)