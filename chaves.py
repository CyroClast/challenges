chaves = 0
linhas = input()

for _ in linhas:
    linha = input()
    for caracter in linha:
        if caracter == "{":
            chaves += 1
        elif caracter == "}":
            chaves -= 1

if chaves != 0:
    print("N")
else:
    print("S")

# WRONG!!!! HAHAHAHAHAHAHAHAHA