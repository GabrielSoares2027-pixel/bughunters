# Lista inicial de frutas e alergias
frutas = ["banana", "maçã", "morango", "abacaxi", "goiaba"]
alergias = ["pólen", "amendoim"]

# Entrada do usuário para adicionar uma fruta na lista de frutas
nova_fruta = input("Digite o nome de uma fruta para adicionar na lista: ").strip().lower()
frutas.append(nova_fruta)

# Entrada do usuário para adicionar uma fruta que causa alergia
fruta_alergica = input("Digite o nome de uma fruta que causa alergia: ").strip().lower()
alergias.append(fruta_alergica)

# Verificação de quais frutas estão na lista de alergias
print("Frutas que causam alergia na lista:")
for fruta in frutas:
    if fruta in alergias:
        print(fruta)
