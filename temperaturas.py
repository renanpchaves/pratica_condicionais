temperatura = int(input('Digite a temperatura atual: \n'))

if temperatura > 25:
    print ('Alerta! Temperatura acima do limite permitido.')
elif temperatura < 10:
    print ('Alerta! Vai congelar!')
else:
    print ('Temperatura agradável.')