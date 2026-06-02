num_turmas = int(input("Digite a quantidade de turmas: "))
total_alunos = 0
for i in range(num_turmas):
    alunos = int(input(f"Digite a quantidade de alunos para a turma {i + 1} (máximo 40): "))
    while alunos > 40:
        print("A turma não pode ter mais de 40 alunos. Tente novamente.")
        alunos = int(input(f"Digite a quantidade de alunos para a turma {i + 1} (máximo 40): "))
    total_alunos += alunos
media_alunos = total_alunos / num_turmas
print(f"O número médio de alunos por turma é: {media_alunos:.2f}")