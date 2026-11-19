# Mini Case 1 - Petshop

print("Bem-vindo ao Petshop!")

nome = input("Digite o nome do cachorro: ")
idade = int(input("Digite a idade do cachorro: "))

# Idade canina
idade_canina = idade * 7

# Valores fixos dos banhos
valor_grande = 75
custo_grande = 20

valor_medio = 60
custo_medio = 15

valor_pequeno = 50
custo_pequeno = 5

# Quantidade de banhos por porte
banhos_grande = int(input("Quantidade de banhos de grande porte: "))
banhos_medio = int(input("Quantidade de banhos de medio porte: "))
banhos_pequeno = int(input("Quantidade de banhos de pequeno porte: "))

# Lucro por porte
lucro_grande = (valor_grande - custo_grande) * banhos_grande
lucro_medio = (valor_medio - custo_medio) * banhos_medio
lucro_pequeno = (valor_pequeno - custo_pequeno) * banhos_pequeno

# Lucro total
lucro_total = lucro_grande + lucro_medio + lucro_pequeno

# Resultado
print("Ola,", nome, "tem", idade_canina, "anos.")
print("Lucro com grande porte: R$", lucro_grande)
print("Lucro com medio porte: R$", lucro_medio)
print("Lucro com pequeno porte: R$", lucro_pequeno)
print("Lucro total nos ultimos 12 meses: R$", lucro_total)