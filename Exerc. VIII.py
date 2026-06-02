quantidade_cds = int(input("Digite a quantidade de CDs: "))
total_investido = 0
for i in range(quantidade_cds):
    valor_cd = float(input(f"Digite o valor do CD {i+1}: "))
    total_investido += valor_cd
valor_medio = total_investido / quantidade_cds
print(f"Valor total investido: R$ {total_investido:.2f}")
print(f"Valor médio gasto em cada CD: R$ {valor_medio:.2f}")