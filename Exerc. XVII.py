codigo = 1
mais_alto = 0
mais_baixo = 999
mais_gordo = 0
mais_magro = 999
soma_altura = 0
soma_peso = 0
contador = 0
while codigo != 0:
    codigo = int(input("Digite o código do cliente (0 para encerrar): "))
    if codigo != 0:
        altura = float(input("Digite a altura do cliente: "))
        peso = float(input("Digite o peso do cliente: "))
        
        soma_altura += altura
        soma_peso += peso
        contador += 1
        
        if altura > mais_alto:
            mais_alto = altura
            codigo_mais_alto = codigo
            
        if altura < mais_baixo:
            mais_baixo = altura
            codigo_mais_baixo = codigo
            
        if peso > mais_gordo:
            mais_gordo = peso
            codigo_mais_gordo = codigo
            
        if peso < mais_magro:
            mais_magro = peso
            codigo_mais_magro = codigo
if contador > 0:
    media_altura = soma_altura / contador
    media_peso = soma_peso / contador
    
    print(f"Cliente mais alto: Código {codigo_mais_alto}, Altura {mais_alto}")
    print(f"Cliente mais baixo: Código {codigo_mais_baixo}, Altura {mais_baixo}")
    print(f"Cliente mais gordo: Código {codigo_mais_gordo}, Peso {mais_gordo}")
    print(f"Cliente mais magro: Código {codigo_mais_magro}, Peso {mais_magro}")
    print(f"Média das alturas: {media_altura:.2f}")
    print(f"Média dos pesos: {media_peso:.2f}")
else:
    print("Nenhum cliente foi registrado.")