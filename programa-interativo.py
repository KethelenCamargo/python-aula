# Programa interativo de mensagens de Natal
# Pede o nome e o estilo de mensagem e monta um cartão no terminal

print("=========================================")
print("      GERADOR DE MENSAGEM DE NATAL       ")
print("=========================================")

# 1. Entrada de dados com input()
destinatario = input("Para quem é a mensagem? ")
remetente = input("Quem está enviando (seu nome)? ")

print("\nEscolha o estilo da mensagem:")
print("1 - Carinhosa (família e amigos)")
print("2 - Profissional (colegas e trabalho)")
print("3 - Divertida / Descontraída")

opcao = input("Digite 1, 2 ou 3: ")

# Cartao de natal com mais de uma opcao de mensagem 
if opcao == "1":
    texto = (
        f"Que este Natal ilumine a sua casa com muita paz, saúde e alegria, {destinatario}! "
        "Obrigado por fazer parte dos meus melhores momentos neste ano."
    )
elif opcao == "2":
    texto = (
        f"Desejo a você e à sua família um excelente Natal e um Ano Novo repleto de "
        f"conquistas, saúde e sucesso, {destinatario}!"
    )
elif opcao == "3":
    texto = (
        f"Ho-ho-ho, {destinatario}! Que o Papai Noel traga muita comida boa, descanso "
        "merecido e zero boletos atrasados neste Natal!"
    )
else:
    texto = f"Feliz Natal e um próspero Ano Novo, {destinatario}!"

# Saída formatada do cartão
print("\n=========================================")
print("            CARTÃO DE NATAL              ")
print("=========================================")
print(f"Olá, {destinatario}!\n")
print(texto)
print(f"\nCom carinho, {remetente}.")
print("=========================================")