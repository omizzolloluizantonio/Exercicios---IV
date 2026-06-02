cidade = []
veiculos = []
acidentes = []
for i in range(5):
    cidade.append(int(input("Digite o código da cidade: ")))
    veiculos.append(int(input("Digite o número de veículos de passeio (em 1999): ")))
    acidentes.append(int(input("Digite o número de acidentes de trânsito com vítimas (em 1999): ")))
maior_indice = acidentes[0] / veiculos[0]
menor_indice = acidentes[0] / veiculos[0]
cidade_maior_indice = cidade[0]
cidade_menor_indice = cidade[0]
for i in range(1, 5):
    indice = acidentes[i] / veiculos[i]
    if indice > maior_indice:
        maior_indice = indice
        cidade_maior_indice = cidade[i]
    if indice < menor_indice:
        menor_indice = indice
        cidade_menor_indice = cidade[i]
media_veiculos = sum(veiculos) / 5
acidentes_menos_2000 = [acidentes[i] for i in range(5) if veiculos[i] < 2000]
if len(acidentes_menos_2000) > 0:
    media_acidentes_menos_2000 = sum(acidentes_menos_2000) / len(acidentes_menos_2000)
else:
    media_acidentes_menos_2000 = 0
print(f"Maior índice de acidentes de trânsito: {maior_indice:.2f} na cidade {cidade_maior_indice}")
print(f"Menor índice de acidentes de trânsito: {menor_indice:.2f} na cidade {cidade_menor_indice}")
print(f"Média de veículos nas cinco cidades juntas: {media_veiculos:.2f}")
print(f"Média de acidentes de trânsito nas cidades com menos de 2.000 veículos de passeio: {media_acidentes_menos_2000:.2f}")