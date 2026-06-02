alunos = []
for i in range(10):
    numero = int(input("Digite o número do aluno: "))
    altura = float(input("Digite a altura do aluno em centímetros: "))
    alunos.append((numero, altura))
aluno_mais_alto = max(alunos, key=lambda x: x[1])
aluno_mais_baixo = min(alunos, key=lambda x: x[1])
print(f"Aluno mais alto: Número {aluno_mais_alto[0]}, Altura {aluno_mais_alto[1]} cm")
print(f"Aluno mais baixo: Número {aluno_mais_baixo[0]}, Altura {aluno_mais_baixo[1]} cm")