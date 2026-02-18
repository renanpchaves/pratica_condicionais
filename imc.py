peso = float(input(f'Digite seu peso[kg, ex: 80.5]: '))
altura = float(input(f'Digite sua altura[m, ex: 1.75]: '))

imc = peso / altura **2

if imc < 18.5:
    print(f'Seu imc é {imc:.2f}. Abaixo do peso.')
elif 18.5 <= imc <= 24.9:
    print(f'Seu imc é {imc:.2f}. Peso ideal.')
elif 25 <= imc <= 29.9:
    print (f'Seu imc é {imc:.2f}. Sobrepeso')
elif 30 <= imc <= 34.9:
    print(f'Seu imc é {imc:.2f}. Obesidade I')
elif 35 <= imc <= 39.9:
    print(f'Seu imc é {imc:.2f}. Obesidade II') 
else:
    print(f'Seu imc é {imc:.2f}. Obesidade III')