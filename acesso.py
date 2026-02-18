horario = int(input('Informe a hora:'))
minuto = int(input('Informe o minuto:'))


if 8 <= horario < 18 and 0 <= minuto < 60 or horario == 18 and minuto == 0:
    print ('Acesso autorizado.')
elif 0 > minuto or minuto > 60 or 0 > horario or horario > 23:
    print ('Horário inválido')
else:
    print ('Acesso negado.')