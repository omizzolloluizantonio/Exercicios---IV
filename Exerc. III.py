def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def main():
    N = int(input("Digite um número inteiro N: "))
    prime_count = 0
    division_count = 0

    print(f"Primos entre 1 e {N}:")
    for num in range(1, N + 1):
        if is_prime(num):
            print(num)
            prime_count += 1
        division_count += 1

    print(f"Número de primos encontrados: {prime_count}")
    print(f"Número de divisões executadas: {division_count}")
if __name__ == "__main__":    main()