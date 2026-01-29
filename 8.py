def atv_8():
    print("Contagem de Vogais")
    
    texto = input("Digite um texto qualquer: ")
    
    vogais = ['a', 'e', 'i', 'o', 'u']
    contagem_vogais = {v: 0 for v in vogais}
    texto_minusculo = texto.lower()
    
    for char in texto_minusculo:
        if char in contagem_vogais:
            contagem_vogais[char] += 1
            
    total_vogais = sum(contagem_vogais.values())

    print("Resultado da Contagem\n")
    print(f"O texto possui um total de {total_vogais} vogais (a, e, i, o, u).")
    
    print("Contagem detalhada:")
    for vogal, cont in contagem_vogais.items():
        print(f"- Vogal '{vogal}': {cont} vezes")

atv_8()