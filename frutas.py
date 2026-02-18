bananas = int(input(f'Quantas bananas foram vendidas?\n'))
macas = int(input(f'Quantas maçãs foram vendidas?'))

if bananas > macas:
    print ('Bananas foram as mais vendidas.')
elif macas > bananas:
    print ('Maçãs foram as mais vendidas.')
else:
    print ('Empate')