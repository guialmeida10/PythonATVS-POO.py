def atv_3():
    print("Calculo de Aumento de Salario")

    salario_atual = float(input("Digite o salario atual do funcionario (R$): "))
    aumento = 0.0

    if salario_atual <= 280.00:
        aumento = 0.20 
    elif salario_atual <= 700.00:
        aumento = 0.15  
    elif salario_atual <= 1500.00:
        aumento = 0.10  
    else: 
        aumento = 0.05 

    valor_aumento = salario_atual * aumento
    novo_salario = salario_atual + valor_aumento

    print(f"Salario atual: R$ {salario_atual:.2f}")
    print(f"Valor do aumento: R$ {valor_aumento:.2f}")
    print(f"Novo salario: R$ {novo_salario:.2f}")

atv_3()