#Numa eleição existem três candidatos. Faça um programa que peça o número total de eleitores. Peça para cada eleitor votar e ao final mostrar o número de votos de cada candidato.
num_eleitores = int(input("Digite o número total de eleitores: "))
votos_candidato1 = 0
votos_candidato2 = 0
votos_candidato3 = 0
for i in range(num_eleitores):
    voto = int(input("Digite o número do candidato (1, 2 ou 3): "))
    if voto == 1:
        votos_candidato1 += 1
    elif voto == 2:
        votos_candidato2 += 1
    elif voto == 3:
        votos_candidato3 += 1
    else:
        print("Voto inválido. Tente novamente.")
print("Número de votos para o candidato 1: {}".format(votos_candidato1))
print("Número de votos para o candidato 2: {}".format(votos_candidato2))
print("Número de votos para o candidato 3: {}".format(votos_candidato3))