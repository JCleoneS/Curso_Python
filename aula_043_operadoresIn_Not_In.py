# O in ele pensa, 'x' coisa está entre o que o usuário digitou
# Not in ele pensa, 'n' coisa não está entre o que o usuário digitou.

nome = input('Digite seu nome.: ')
encontrar = input('Digite o que você quer encontrar no seu nome.: ')

if encontrar in nome:
    print(f'O --> {encontrar} <--, existe no seu nome')

else:
    print(f'O --> {encontrar} <--, não existe no seu nome')