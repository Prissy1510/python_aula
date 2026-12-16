
p1 = {"nome": "Ana", "idade": 28, "cargo": "Desenvolvedora"}
p2 = {"nome": "Carlos", "idade": 31, "cargo": "Analista"}
p3 = {"nome": "Bia", "idade": 25, "cargo": "Estagiária"}

pessoas = [p1, p2, p3]

print(pessoas[0]["nome"])

print(pessoas[1]["cargo"])

print(pessoas[2]["idade"])


produto = {"nome": "Teclado", "preço": 120.50, "categoria": "Periféricos", "estoque": 10}

produtos = [
    produto,
    {"nome": "Mouse", "preço": 65.00, "categoria": "Periféricos", "estoque": 15},
    {"nome": "Monitor", "preço": 850.00, "categoria": "Vídeo", "estoque": 12}
]

print("Primeiro produto:", produtos[0]["nome"])


print("Preço do segundo:", produtos[1]["preço"])


produtos[2]["estoque"] = 9


print("Lista atualizada:", produtos)