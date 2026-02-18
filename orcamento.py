despesas = float(input('Digite, em reais, o quanto gastou esse mês? (R$):'))
limite = 3000

if despesas > limite:
    excesso = despesas - limite
    print (f'Você perdeu a linha, gastou R${excesso:.2f} além.')
elif despesas == limite:
    print('Gastou exatamente o limite.')
else:
    sobra = limite - despesas
    print (f'Ficou dentro do orçamento, sobrando R${sobra:.2f} nesse mês.')