# Cadastre pares nome e nota (0–10) repetidamente até o usuário digitar fim no nome.
# Ao final:
# mostre a quantidade de alunos;
# a média da turma;
# o melhor e o pior aluno (nome e nota).
# Desconsidere cadastros vazios e valide notas fora do intervalo.
alunos = []

while True:
    nome = input("Digite o nome do aluno (ou 'fim' para encerrar): ").strip()
    if nome.lower() == "fim":
        break
    if nome == "":
        print(" Nome vazio ignorado.")
        continue

    try:
        nota = float(input(f"Digite a nota de {nome} (0 a 10): "))
    except ValueError:
        print(" Nota inválida! Digite um número.")
        continue

    if nota < 0 or nota > 10:
        print(" Nota fora do intervalo (0–10).")
        continue

    alunos.append((nome, nota))

# Processamento final
if len(alunos) == 0:
    print("\nNenhum aluno foi cadastrado.")
else:
    qtd = len(alunos)
    media = sum(nota for _, nota in alunos) / qtd
    melhor = max(alunos, key=lambda x: x[1])
    pior = min(alunos, key=lambda x: x[1])

    print("\n--- RESULTADOS ---")
    print(f"Quantidade de alunos: {qtd}")
    print(f"Média da turma: {media:.2f}")
    print(f"Melhor aluno: {melhor[0]} com nota {melhor[1]}")
    print(f"Pior aluno: {pior[0]} com nota {pior[1]}")
    
