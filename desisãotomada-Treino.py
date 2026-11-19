
print("===== JUNTOFIT - PROMO TREINA JUNTO =====")

nome = input("Digite seu nome: ")
contagem = 0

print("Olá,", nome)
print("Bem-vindo à JUNTOFIT!")

while contagem < 21:

    resposta = input("Você passou pela catraca hoje? (sim/não): ")

    if resposta == "sim":
        contagem = contagem + 1

        print(nome, "VOCÊ ESTÁ PARTICIPANDO DA NOSSA PROMO TREINA JUNTO")
        print("Dias consecutivos:", contagem)

    elif resposta == "não":
        contagem = 0

        print(nome, "NÃO PASSOU PELA CATRACA HOJE")
        print("NÃO CONCLUÍDO")
        print("QUE BOM VER VOCÊ DE VOLTA,", nome)
        print("A PARTIR DE AGORA INICIAMOS MAIS UMA CONTAGEM")
        print("DE 21 DIAS PARA A PROMO TREINA JUNTO.")

    else:
        print("Resposta inválida. Digite sim ou não.")

print("UHUU,", nome, "!")
print("AGORA VOCÊ PODE PRESENTEAR UM AMIGO OU AMIGA PARA TREINAR COM VOCÊ")
print("SUCESSO! VOCÊ COMPLETOU 21 DIAS CONSECUTIVOS!")
