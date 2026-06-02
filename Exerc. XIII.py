temperaturas = []
while True:
    temp = input("Digite uma temperatura (ou 'sair' para encerrar): ")
    if temp.lower() == 'sair':
        break
    try:
        temperaturas.append(float(temp))
    except ValueError:
        print("Por favor, digite um número válido ou 'sair' para encerrar.")
if temperaturas:
    menor = min(temperaturas)
    maior = max(temperaturas)
    media = sum(temperaturas) / len(temperaturas)
    print(f"Menor temperatura: {menor}")
    print(f"Maior temperatura: {maior}")
    print(f"Média das temperaturas: {media:.2f}")
else:
    print("Nenhuma temperatura foi informada.")