
#Exercício 5 — Monitoramento de equipamentos

equipamentos = [
    {"nome": "Equipamento 01", "temperatura": 25},
    {"nome": "Equipamento 02", "temperatura": 32},
    {"nome": "Equipamento 03", "temperatura": 28},
    {"nome": "Equipamento 04", "temperatura": 35}
]

for equipamento in equipamentos:
    if equipamento["temperatura"] > 30:
        equipamento["status"] = "ALERTA"
    else:
        equipamento["status"] = "NORMAL"

    print(equipamento["nome"], "-", equipamento["status"])

#Exercício 6 — Central de monitoramento

servidores = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60}
]

for servidor in servidores:
    if servidor["temperatura"] > 30 or servidor["umidade"] > 70:
        servidor["status"] = "ALERTA"
    else:
        servidor["status"] = "NORMAL"

    print(servidor["nome"], "-", servidor["status"])



