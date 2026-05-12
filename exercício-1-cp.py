temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]
sala = 0

for linha in temperaturas:
    soma = 0
    contador = 0
    sala = sala + 1

    for numero in linha:
        soma = soma + numero

        if numero >= 33:
            contador = contador + 1

    media = soma / 4
    print(f"Sala: {sala}")
    print(f"Média: {media}")
    print(f"Números críticos: {contador}")

