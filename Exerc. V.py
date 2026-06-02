#programa que peça para n pessoas a sua idade, ao final o programa deverá verificar se a média de idade da turma varia entre 0 e 25,26 e 60 e maior que 60; e então, dizer se a turma é jovem, adulta ou idosa, conforme a média calculada..
quant = int(input("Digite o número de pessoas: "))
idades = []
for i in range(quant):
    idade = int(input("Digite a idade da pessoa {}: ".format(i+1)))
    idades.append(idade)
media_idade = sum(idades) / quant
if media_idade >= 0 and media_idade <= 25:
    print("A turma é jovem.")
elif media_idade >= 26 and media_idade <= 60:
    print("A turma é adulta.")
else:
    print("A turma é idosa.")