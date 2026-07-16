S = int(input())
A = int(input())
B = int(input())
resposta = 0

for num in range(A, B+1):
    digitos = [int(digito) for digito in str(num)]
    soma = sum(digitos)
    if soma == S:
        resposta += 1

print(resposta)