def atv_2():
    print("Calculo da Area")

    base = float(input("Digite o valor da base do terreno: "))
    altura = float(input("Digite o valor da altura do terreno: "))

    area = base * altura

    print(f"O tamanho do terreno e: {area:.2f}")

    if area > 100:
        print("Terreno Grande")
    else:
        print("Terreno Pequeno")

atv_2()