salario_inicial = float(input("Digite o salário inicial do funcionário: "))
ano_contratacao = 1995
aumento_percentual = 1.5
salario_atual = salario_inicial
for ano in range(ano_contratacao + 1, 2024):
    salario_atual += salario_atual * (aumento_percentual / 100)
    aumento_percentual *= 2
print(f"O salário atual do funcionário é: R$ {salario_atual:.2f}")