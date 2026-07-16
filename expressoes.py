linhas = int(input())

for _ in range(linhas):
    linha = input()
    parenteses = 0
    colchetes = 0
    chaves = 0
    ultimo = None
    ok = True

    for caracter in linha:
        if caracter == "(":
            parenteses += 1
        elif caracter == "[":
            colchetes += 1
        elif caracter == "{":
            chaves += 1
        elif caracter == ")":
            if parenteses == 0 or ultimo == "(":
                ok = False
                break
            else:
                parenteses -= 1
        elif caracter == "]":
            if colchetes == 0 or ultimo == "[":
                ok = False
                break
            else:
                chaves -= 1
        elif caracter == "}":
            if chaves == 0 or ultimo == "{":
                ok = False
                break
            else:
                chaves -= 1
    if ok == True and parenteses + colchetes + chaves == 0:
        print("S")
    else:
        print("N")