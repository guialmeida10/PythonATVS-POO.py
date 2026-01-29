def atv_7():
    print("Media de Idade e Pessoas Acima da Media")
    
    lista_pessoas = []
    total_idade = 0
    n_pessoas = 3 

    print(f"Digite o nome e a idade de {n_pessoas} pessoas:")

    for i in range(n_pessoas):
        print(f"\nPessoa {i + 1}")
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        
        lista_pessoas.append({"nome": nome, "idade": idade})
        total_idade += idade

    media_idade = total_idade / n_pessoas

    print(f"Resultados")
    print(f"Media de idade do grupo: {media_idade:.1f} anos")

    print("\nPessoas com idade superior a media:")
    pessoas_acima_media = False
    for pessoa in lista_pessoas:
        if pessoa["idade"] > media_idade:
            print(f"Nome: {pessoa['nome']}, Idade: {pessoa['idade']}")
            pessoas_acima_media = True

    if not pessoas_acima_media:
        print("Nenhuma pessoa tem idade superior a media.")

atv_7()