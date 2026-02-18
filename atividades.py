import os

def pedir_dias(mensagem):
    dias = int(input(mensagem))
    if dias < 0:
        os.system('cls')
        print ('Numeros negativos não permitidos')
        exit()
    return dias

def resultado(total):
    print (f'O total foi {total}')
    input('Tecle enter para sair. ')
    os.system('cls')

ativ_a = pedir_dias('Informe os dias para a atividade A\n')
ativ_b = pedir_dias('Informe os dias para a atividade B\n')
ativ_c = pedir_dias('Informe os dias para a atividade C\n')

total = ativ_a+ativ_b+ativ_c

resultado(total)