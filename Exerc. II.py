num = int(input("Digite um número inteiro: "))
if num < 2:
    print(f"{num} não é um número primo.")
else:
    primo = True
    divisores = []
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            primo = False
            divisores.append(i)
            if i != num // i:
                divisores.append(num // i)
    if primo:
        print(f"{num} é um número primo.")
    else:
        print(f"{num} não é um número primo. Ele é divisível por: {', '.join(map(str, divisores))}.")