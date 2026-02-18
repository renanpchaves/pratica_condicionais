notas = []

for i in range(3):
    nota = float(input(f'Digite a nota da A{i+1}: '))
    
    if nota < 0 or nota > 10:
        print ('Nota inválida. Deve ser entre 0 e 10.')
        exit()
    notas.append(nota)
    
media = sum(notas) / len(notas)
if media >= 7:
    print (f'\n Sua média foi {media:.2f}. Aprovado')
elif 5 <= media < 7:
    print (f'\n Sua média foi {media:.2f}. Recuperação')
else:
    print (f'\n Sua média foi {media:.2f}. Reprovado')