def main():
    N = int(input("Digite o número de notas: "))
    total = 0

    for i in range(N):
        nota = float(input(f"Digite a nota {i + 1}: "))
        total += nota

    media = total / N
    print(f"A média aritmética das notas é: {media:.2f}")
if __name__ == "__main__":
    main()  