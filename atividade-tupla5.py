
# Criando uma tupla com 5 dados
dados = ("Ana", "Bruno", "Carlos", "Daniel", "Eduardo")

# Transformando a tupla em lista
dados = list(dados)

# Adicionando 2 dados extras
dados.append("Felipe")
dados.append("Gabriel")

# Removendo o primeiro dado
dados.pop(0)

# Removendo o último dado
dados.pop()

# Mostrando o primeiro dado da lista
print("Primeiro dado:", dados[0])

# Mostrando a quantidade de dados
print("Quantidade de dados:", len(dados))

# Criando um dicionário
pessoa = {
    "Nome": "Caique",
    "Idade": 25,
    "Profissão": "QA"
}

# Mostrando somente o nome
print(pessoa["Nome"])
