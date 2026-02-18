renda = float(input('Digite sua renda mensal em R$: '))
parcela = int(input('Digite o valor da parcela em R$: '))

porcentagem = (parcela / renda) * 100

if porcentagem > 30:
    print (f'Operação negada, a parcela desejada é {porcentagem:.2f}% do seu salário.')
else: 
    print (f'Operação aceita, a parcela desejada é {porcentagem:.2f}% do seu salário.')