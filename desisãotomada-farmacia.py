
print("===== FARMÁCIA MINHA FARMA =====")

nome = input("Digite o nome do cliente: ")
total = 0
continuar = "sim"

print("Olá,", nome)
print("Bem-vindo à MINHA FARMA!")

while continuar == "sim":

    valor = float(input("Digite o valor do produto: R$ "))

    if valor > 0:
        total = total + valor
        print("Total da compra: R$", total)

    elif valor == 0:
        print("O valor do produto não pode ser zero.")

    else:
        print("Valor inválido.")

    continuar = input("Deseja adicionar outro produto? (sim/não): ")

print("===== NOTA FISCAL =====")
print("Cliente:", nome)
print("Total da compra: R$", total)

if total >= 100:
    print("SUCESSO!")
    print("SUA SAÚDE É O QUE IMPORTA.")
    print("APRESENTE ESSE CUPOM EM SUA PRÓXIMA COMPRA")
    print("E GANHE R$10 REAIS DE DESCONTO.")

else:
    print("NÃO CONCLUÍDO")
    print("OBRIGADO POR ESCOLHER A MINHA FARMA.")
    print("VOCÊ SABIA QUE COMPRAS ACIMA DE R$100 REAIS")
    print("GERAM UM VOUCHER DE R$10 REAIS DE DESCONTO")
    print("PARA A PRÓXIMA COMPRA?")
