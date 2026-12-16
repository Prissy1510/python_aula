#operadores de comparação
# == , => , =< , != , < , > ,

print(10 == 10)
print(10 != 10)
print(10 > 11)
print(10 < 11)
print(10 <= 15)
print(10 >= 15)
print("Priscilla" == "Priscilla")
print("10" == "dez") #pesquisar

#condicionais
#if else elif

#palavra reservada do python
if 10 != 10 :
    print("Entrou no if.")


idade = 17
acompanhante = True

if idade >= 18:
    print("Liberado sem acompanhante")
    print("Tem acompanhante?")

elif acompanhante == True:
    print("Somente com acompanhante!")

else:
    print("Não pode entrar!")


    #exercício 1 temperatura
    
    temperatura = float(input("Digite a temperatura da máquina (°C): "))

if temperatura >= 80:
    print("ALERTA: temperatura elevada!")
else:
    print("Temperatura normal.")

    #exercício 2 monitoramento

    temperatura = float(input("Digite a temperatura inicial da máquina (°C): "))

while temperatura < 80:
    print("Monitorando equipamento...")
    temperatura = temperatura + 5

print("ALERTA: temperatura elevada!")

 #exercício 3 verificação de sensores

sensores = ["Sensor 01", "Sensor 02", "Sensor 03", "Sensor 04"]

for sensor in sensores:
    print("Verificando", sensor)

 #exercício 4 sensores de alerta

sensores = [
    {"nome": "Sensor 01", "temperatura": 25},
    {"nome": "Sensor 02", "temperatura": 31},
    {"nome": "Sensor 03", "temperatura": 24},
    {"nome": "Sensor 04", "temperatura": 35}
]

for sensor in sensores:
    if sensor["temperatura"] > 30:
        print(sensor["nome"], "- ALERTA")
    else:
        print(sensor["nome"], "- OK")



