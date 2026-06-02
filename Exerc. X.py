preco_pao = float(input("Preço do pão: R$ "))
print("Panificadora Pão de Ontem - Tabela de preços")
for i in range(1, 51):
    preco_total = preco_pao * i
    print(f"{i} - R$ {preco_total:.2f}")