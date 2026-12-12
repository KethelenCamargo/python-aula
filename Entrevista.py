#Programa de entrevista simples
#Faz perguntas básicas ao usuário e devolve um resumo na tela

print("=== MINI ENTREVISTA ===")

nome = input("Qual é o seu nome? ")
area = input("Qual área de tecnologia você está explorando agora? ")
ferramenta = input("Qual ferramenta ou linguagem você mais gostou de usar hoje? ")
#resumo da entrevista 
print("\n--- Resumo da Entrevista ---")
print(f"Candidato(a): {nome}")
print(f"Área de interesse: {area}")
print(f"Destaque de hoje: {ferramenta}")
print(f"Obrigado pela conversa, {nome}! Sucesso na sua jornada.")