distancia = int(input('Digite quanto percorreu em KM: '))

if 0 < distancia <= 100:
    print (f'Percorreu {distancia}. Valor do pedágio: R$10.00.')
elif 100 < distancia <= 200:
    print (f'Percorreu {distancia}. Valor do pedágio: R$20.00.')
elif distancia > 200:
    print (f'Percorreu {distancia}. Valor do pedágio: R$30.00.')
else:
    print ('A distancia percorrida precisa ser acima de 0.')
