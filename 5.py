def atv_5():
    print("Processamento de 100 Numeros")
    tot_num = 100

    soma_positivos = 0
    cont_negativos = 0
    soma_negativos = 0
    cont_positivos = 0

    print(f"{tot_num} numeros inteiros.")

    for i in range(1, tot_num + 1):
        num = int(input(f"Digite o {i}(primeiro) numero: "))
        
        if num > 0:
            soma_positivos += num
            cont_positivos += 1
        elif num < 0:
            soma_negativos += num
            cont_negativos += 1

    media_negativos = 0
    if cont_negativos > 0:
        media_negativos = soma_negativos / cont_negativos

    media_positivos = 0
    if cont_positivos > 0:
        media_positivos = soma_positivos / cont_positivos

    diferenca_contagem = cont_positivos - cont_negativos

    print("Resultados dos Calculos")
    print(f"Soma dos numeros positivos: {soma_positivos}")
    print(f"Contagem de numeros negativos: {cont_negativos}")
    print(f"Media dos numeros negativos: {media_negativos:.2f}")
    print(f"Media dos numeros positivos: {media_positivos:.2f}")
    print(f"Diferenca (Total Positivos - Total Negativos): {diferenca_contagem}")

atv_5()