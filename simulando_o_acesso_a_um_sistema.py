print('para ter acesso ao sistema escreva as seguintes informações:')
nome = str(input('nome: '))
idade = int(input('idade: '))
if idade <=12:
    print('acesso negado, muito novo para usar o sistema')
else:
    pass
if 12 <= idade <= 17:
    print('acesso permitido, mas com restrição.')
    print('bem vindo {}'.format(nome))
else:
    pass
if idade >= 18 :
    print('acesso total liberado.')
    print('bem vindo {}'.format(nome))
else:
    pass
if nome == '':
    print('nome inválido.')
else:
    pass
