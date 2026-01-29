def atv_1():
    print("Comparar dois valores e mostrar o maior.")

    valor1 = float(input("Digite o primeiro numero: "))
    valor2 = float(input("Digite o segundo numero: "))

    if valor1 > valor2:
        maior = valor1
    elif valor2 > valor1:
        maior = valor2
    else:
        print("Os numeros sao iguais.")
        return

    print(f"Os numeros digitados foram: {valor1} e {valor2}")
    print(f"O maior numero e: {maior}")

atv_1()