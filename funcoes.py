print(3 + 2 * 7)
print((3 + 2) * 7)
print(3 + 2 + 7 - 10)
print(3 + 2 + 7 - 10 / 2)

#Declare uma função chamada soma que recebe dois números  e retorna a soma deles

def somar(num1, num2):
    soma = num1 + num2
    return soma


soma = somar(2 , 5)
print(soma)

#Declare uma função chamada multi que recebe dois números  e retorna a multiplicação deles

def multi(num1, num2):
    vezes = num1 * num2
    return vezes

vezes = multi(7 , 2)
print(vezes)