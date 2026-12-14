# Pedindo, convertendo e guardando nas variáveis
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
cidade = input("Digite sua cidade: ")
trabalhando = bool(int(input("Está trabalhando? Digite 1 para sim, 0 para não: ")))

# Apresentando o resumo com o valor e o tipo de cada dado
print("Nome:", nome, type(nome))
print("Idade:", idade, type(idade))
print("Altura:", altura, type(altura))
print("Cidade:", cidade, type(cidade))
print("Trabalhando:", trabalhando, type(trabalhando))