"""Faça um programa que leia e valide as seguintes informações:

Nome: maior que 3 caracteres;
Idade: entre 0 e 150;
Salário: maior que zero;
Sexo: 'f' ou 'm';
Estado Civil: 's', 'c', 'v', 'd';
"""
#entrada do nome
nome = input('Digite seu nome')
while len(nome)<3:
    nome = input ('Digite o Nome')
#entrada da idade
idade = int(input('Digite sua idade [0 a 150]'))
#validação da idade
while idade <0 or idade>150:
        idade = int(input('Digie a idade [0-150]'))


"""

    Salario = (input('Digite seu salário'))
    sexo = (input('Digite seu sexo [f /m]'))
    civil = (input('Digite seu estado civil [s, c, v, d]'))
    if nome == senha:
        print("Digite um valor válido")
    else:
        print("Você digitou um valor válido")
        break #interrompe
    '''
"""

  
 

