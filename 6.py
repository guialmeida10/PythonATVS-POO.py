def atv_6():
    print("Sequencia de Fibonacci")

    n = int(input("Digite um numero inteiro (N) para a seq de Fibonacci: "))

    if n < 1:
        print("O numero deve ser maior ou igual a 1.")
        return

    a, b = 0, 1
    sequencia = []

    for _ in range(n):
        sequencia.append(a)
        a, b = b, a + b
    
    print(f"A sequencia de Fibonacci ate o {n} termo é:")
    print(sequencia)

atv_6()