def estatisca(*args):
    soma = sum(args)
    media = soma / len(args)
    menor = min(args)
    maior = max(args)
    print(f'os numeros digitados foram {args}')
    print(f'a media é {media}')
    print(f'o menor numero é {menor}')
    print(f'o maior é {maior}')

lista = []
while True:
    n = int(input('digite um numero: '))
    lista.append(n)
    r = input('quer continuar s/n: ')
    if r == 'n':
        break

estatisca(*lista)
