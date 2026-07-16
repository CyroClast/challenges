N = int(input())
recebido = []
soma = []
ultimo_registro = None

for k in range(N):
    #print(f"Loop {k}")
    registro, X = list(input().split())
    X = int(X)

    #print(f"ultimo_registro = {ultimo_registro}, registro = {registro}")
    if ultimo_registro != 'T' and registro != 'T':
        #print(f"adding one second to all messages..")
        for mensagem in recebido:
            mensagem[1] += 1
        #print(f"recebido is now equal to {recebido}")

    #print(f"Event: {registro} {X}")

    match registro:
        case 'R':
            recebido.append([X, 0])
            #print(f"recebido is now equal to {recebido}")
        case 'E':
            index_soma = next((i for i, (x, t) in enumerate(soma) if x == X), None)
            if index_soma is None:
                soma.append([X, 0])
                index_soma = len(soma)-1
            index_recebido = next((i for i, (x, t) in enumerate(recebido) if x == X), None)
            soma[index_soma][1] += recebido[index_recebido][1]
            del recebido[index_recebido]

            #print(f"soma is now equal to {soma}")
            #print(f"recebido is now equal to {recebido}")
        case 'T':
            for mensagem in recebido:
                mensagem[1] += X
            #print(f"recebido is now equal to {recebido}")

    ultimo_registro = registro
    #print(f"End of loop {k} \n")

for mensagem in recebido:
    index_soma = next((i for i, (x, t) in enumerate(soma) if x == mensagem[0]), None)
    if index_soma is not None:
        soma[index_soma][1] = -1
    else:
        soma.append([mensagem[0], -1])
soma.sort(key=lambda pair: pair[0])

for total in soma:
    print(f"{total[0]} {total[1]}")